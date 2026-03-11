from __future__ import annotations

import time
import random
import requests
import multiprocessing as mp
from dataclasses import dataclass
from typing import List, Dict, Optional, Any, Type
from collections import defaultdict

from tiger_api.logger import (
    get_logger,
    set_worker_log_queue,
    init_log_listener,
    stop_log_listener,
)

# ----------------------------
# Constants / helpers
# ----------------------------
RETRY_STATUS = {429, 500, 502, 503, 504}

SENTINEL_SYM = "__DONE__"
SENTINEL_RAW = ("__DONE__", None, None)   # (code, symbol, raw)
SENTINEL_CLEAN = "__DONE__"


@dataclass
class RateLimiter:
    """
    Cross-process global limiter:
    uses Manager-backed lock/value for spawn-safety.
    """
    rate_per_sec: float
    lock: Any
    last: Any

    def __post_init__(self):
        if self.rate_per_sec <= 0:
            raise ValueError("rate_per_sec must be > 0")
        self.min_interval = 1.0 / float(self.rate_per_sec)

    def acquire(self) -> None:
        with self.lock:
            now = time.time()
            wait = self.min_interval - (now - float(self.last.value))
            if wait > 0:
                time.sleep(wait)
            self.last.value = time.time()


@dataclass(frozen=True, slots=True)
class SchemaSpec:
    """
    描述：
    - 从 cleaned item 的哪个 key 取数据
    - 对应哪个 ORM class（需要有 save_bulk classmethod）
    """
    key: str
    orm_cls: Type[Any]


class Recorder:
    """
    Multi-process pipeline recorder:
      codes -> download_workers -> raw_queue -> clean_workers -> clean_queue -> saver(s)

    Assumptions:
    - cleaner.clean(raw_json, context=...) returns:
        dict[str, list[dict] | dict | None]   OR  list[that dict]
      (即：可以是单个 cleaned dict，也可以是多个 cleaned dict 的 list)
    - schema_map is List[SchemaSpec]
    - orm_cls.save_bulk(list[dict], force_update=True) exists
    """

    cleaner = None
    base_url: str = ""
    endpoint: str = ""
    api_token: str = ""
    params: Optional[Dict] = None
    token_param_name: str = "api_token"

    # saver buffering threshold
    save_size = 1000

    # queue sizes (avoid unbounded RAM growth)
    raw_queue_maxsize = 5000
    clean_queue_maxsize = 5000

    # requests
    request_timeout = 20  # seconds

    # retry tuning
    max_retries = 3
    base_delay = 0.5
    max_delay = 20.0
    respect_retry_after = True

    # rate limiter
    global_rate_per_sec: Optional[float] = None

    # schema routing
    schema_map: Optional[List[SchemaSpec]] = None

    def __init__(
        self,
        cleaner,
        query_params: Optional[Dict[str, Any]] = None,
        schema_map: Optional[List[SchemaSpec]] = None,
        **kwargs,
    ):
        self.cleaner = cleaner
        self.query_params = query_params
        self.schema_map = schema_map or []
        self.context = dict(kwargs)  # 默认上下文，如 exchange='NASDAQ'

        # logging
        self.log_queue = mp.Queue()
        init_log_listener(self.log_queue, name=self.__class__.__name__)
        self._log_listener_managed = True
        self.logger = get_logger(self.__class__.__name__)
        set_worker_log_queue(self.log_queue)

        # pipeline queues
        self.code_queue: mp.Queue = mp.Queue()
        self.raw_queue: mp.Queue = mp.Queue(maxsize=self.raw_queue_maxsize)      # (code, symbol, raw_json)
        self.clean_queue: mp.Queue = mp.Queue(maxsize=self.clean_queue_maxsize) # cleaned dict OR list[cleaned dict]

        # rate limiter (spawn-safe)
        self._manager = mp.Manager() if self.global_rate_per_sec else None
        self.rate_limiter: Optional[RateLimiter] = None
        if self.global_rate_per_sec:
            lock = self._manager.Lock()
            last = self._manager.Value("d", 0.0)
            self.rate_limiter = RateLimiter(self.global_rate_per_sec, lock=lock, last=last)

        if not self.schema_map:
            # saver 依赖 schema_map 才知道写哪个表
            self.logger.warning("schema_map is empty. Saver will do nothing.")

    # ----------------------------
    # URL / fetch
    # ----------------------------
    def build_url(self, symbol: str):
        query = {
            self.token_param_name: self.api_token,
            **(self.params or {}),
            **(self.query_params or {}),
        }
        # 支持 endpoint 里用 {symbol}，也支持不用
        url = f"{self.base_url}/{self.endpoint}".format(symbol=symbol)
        return url, query

    def get_symbol(self, code: str, context: Dict[str, Any]) -> str:
        return code

    def get_data(self, session: requests.Session, url: str, params: Dict[str, Any]):
        """
        ✅ 修复点：
        - 传入 session（不要每次 new Session）
        - 正确处理 retry/backoff
        """
        timeout = self.request_timeout
        max_retries = self.max_retries
        base_delay = self.base_delay
        max_delay = self.max_delay
        respect_retry_after = self.respect_retry_after

        for attempt in range(max_retries + 1):
            try:
                if self.rate_limiter:
                    self.rate_limiter.acquire()

                resp = session.get(url, params=params, timeout=timeout)

                if resp.status_code not in RETRY_STATUS:
                    resp.raise_for_status()
                    return resp.json()

                # retry backoff
                delay = min(max_delay, base_delay * (2 ** attempt))
                delay *= (0.5 + random.random())

                if respect_retry_after and resp.status_code == 429:
                    ra = resp.headers.get("Retry-After")
                    if ra:
                        try:
                            delay = max(delay, float(ra))
                        except ValueError:
                            pass

                time.sleep(delay)

            except (requests.RequestException, ValueError):
                if attempt >= max_retries:
                    return None
                delay = min(max_delay, base_delay * (2 ** attempt))
                delay *= (0.5 + random.random())
                time.sleep(delay)

        return None

    # ----------------------------
    # clean/save hooks
    # ----------------------------
    def clean_data(self, data, context=None):
        return self.cleaner.clean(data, context=context)

    def save_data(self, orm_cls: Type[Any], records: List[Dict[str, Any]]):
        """
        默认：orm_cls 必须是“schema class”，且提供 save_bulk
        """
        orm_cls.save_bulk(records, force_update=True)

    # --------------------------
    # Pipeline workers
    # --------------------------
    def _download_worker(self):
        set_worker_log_queue(self.log_queue)
        logger = get_logger("recorder_downloader")
        session = requests.Session()

        while True:
            code = self.code_queue.get()
            if code == SENTINEL_SYM:
                break

            symbol = self.get_symbol(code, self.context)

            try:
                url, params = self.build_url(symbol)
                raw = self.get_data(session, url, params)

                if raw:
                    self.raw_queue.put((code, symbol, raw))
                    logger.info(f"[download] ok: {symbol}")
                else:
                    logger.warning(f"[download] empty or failed: {symbol}")

            except Exception as e:
                logger.error(f"[download] {symbol} failed: {e}", exc_info=True)

        try:
            session.close()
        except Exception:
            pass

        logger.info("[download] DONE")

    def _clean_worker(self):
        set_worker_log_queue(self.log_queue)
        logger = get_logger("recorder_cleaner")

        while True:
            item = self.raw_queue.get()
            if item == SENTINEL_RAW:
                break

            code, symbol, raw = item
            context = {**self.context, "symbol": symbol, "code": code}

            try:
                cleaned = self.clean_data(raw, context=context)
                if cleaned:
                    self.clean_queue.put(cleaned)
                    logger.info(f"[clean] ok: {symbol}")
                else:
                    logger.warning(f"[clean] no data: {symbol}")
            except Exception as e:
                logger.error(f"[clean] {symbol} failed: {e}", exc_info=True)

        logger.info("[clean] DONE")

    def _saver_worker(self):
        """
        ✅ 正确逻辑：
        - clean_queue 出来的是 cleaned_dict 或 list[cleaned_dict]
        - schema_map 是 List[SchemaSpec]，用于从 cleaned_dict 取数据并路由到 orm_cls
        """
        set_worker_log_queue(self.log_queue)
        logger = get_logger("recorder_saver")

        buffers = defaultdict(list)  # orm_cls -> list[dict]

        if not self.schema_map:
            logger.warning("[save] schema_map empty: saver will exit immediately.")
            # drain until sentinel to avoid blocking join
            while True:
                item = self.clean_queue.get()
                if item == SENTINEL_CLEAN:
                    break
            logger.info("[save] DONE (schema_map empty)")
            return

        while True:
            item = self.clean_queue.get()
            if item == SENTINEL_CLEAN:
                break

            cleaned_items = item if isinstance(item, list) else [item]

            for cleaned in cleaned_items:
                if not isinstance(cleaned, dict):
                    continue

                for spec in self.schema_map:
                    data = cleaned.get(spec.key)
                    if not data:
                        continue

                    if isinstance(data, dict):
                        data = [data]

                    buffers[spec.orm_cls].extend(data)

                    if len(buffers[spec.orm_cls]) >= self.save_size:
                        try:
                            self.save_data(spec.orm_cls, buffers[spec.orm_cls])
                            logger.info(f"[save] saved {spec.orm_cls.__name__}: {len(buffers[spec.orm_cls])}")
                            buffers[spec.orm_cls].clear()
                        except Exception as e:
                            logger.error(f"[save] failed {spec.orm_cls.__name__}: {e}", exc_info=True)

        # flush all
        for orm_cls, buf in buffers.items():
            if not buf:
                continue
            try:
                self.save_data(orm_cls, buf)
                logger.info(f"[save] final {orm_cls.__name__}: {len(buf)}")
            except Exception as e:
                logger.error(f"[save] final failed {orm_cls.__name__}: {e}", exc_info=True)

        logger.info("[save] DONE")

    # --------------------------
    # Orchestration
    # --------------------------
    def run_pipeline(
        self,
        codes: List[str],
        *,
        download_workers: int = 8,
        clean_workers: int = 4,
        savers: int = 1,
    ):
        if not codes:
            self.logger.error("No codes provided.")
            return

        savers = max(1, int(savers))
        clean_workers = max(1, int(clean_workers))
        download_workers = max(1, int(download_workers))

        # Fill code queue
        for code in codes:
            self.code_queue.put(code)

        saver_ps = [mp.Process(target=self._saver_worker) for _ in range(savers)]
        clean_ps = [mp.Process(target=self._clean_worker) for _ in range(clean_workers)]
        dl_ps = [mp.Process(target=self._download_worker) for _ in range(download_workers)]

        for p in saver_ps + clean_ps + dl_ps:
            p.start()

        # stop downloaders
        for _ in range(download_workers):
            self.code_queue.put(SENTINEL_SYM)
        for p in dl_ps:
            p.join()

        # stop cleaners
        for _ in range(clean_workers):
            self.raw_queue.put(SENTINEL_RAW)
        for p in clean_ps:
            p.join()

        # stop savers
        for _ in range(savers):
            self.clean_queue.put(SENTINEL_CLEAN)
        for p in saver_ps:
            p.join()

        if self._log_listener_managed:
            stop_log_listener()

        # manager cleanup
        if self._manager is not None:
            try:
                self._manager.shutdown()
            except Exception:
                pass


class ExchangeRecorder(Recorder):
    def __init__(
        self,
        cleaner,
        query_params: Optional[Dict[str, Any]] = None,
        schema_map: Optional[List[SchemaSpec]] = None,
        *,
        exchange: str,
        **kwargs,
    ):
        if not exchange or not str(exchange).strip():
            raise ValueError(f"{self.__class__.__name__} requires a non-empty exchange")

        exchange = str(exchange).strip()

        # 冲突检查：kwargs 里也带 exchange，必须一致
        if "exchange" in kwargs and kwargs["exchange"] is not None:
            if str(kwargs["exchange"]).strip() != exchange:
                raise ValueError(
                    f"Exchange conflict: exchange={exchange!r} but kwargs['exchange']={kwargs['exchange']!r}"
                )

        kwargs["exchange"] = exchange

        super().__init__(
            cleaner=cleaner,
            query_params=query_params,
            schema_map=schema_map,
            **kwargs,
        )

    def get_symbol(self, code: str, context: Dict[str, Any]) -> str:
        exchange = context.get("exchange")
        return f"{code}.{exchange}"


if __name__ == "__main__":
    mp.set_start_method("spawn", force=True)

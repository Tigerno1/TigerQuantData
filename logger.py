# global_logger.py
from __future__ import annotations

import logging
import os
from logging.handlers import QueueHandler, QueueListener, TimedRotatingFileHandler
from colorlog import ColoredFormatter

LOG_DIR = "./logs"
LOG_BACKUP_COUNT = 30

_log_queue = None
_listener: QueueListener | None = None
_logger_cache: dict[str, logging.Logger] = {}


def init_log_listener(queue, name="app", log_dir=LOG_DIR, level=logging.INFO):
    """
    只在主进程调用：创建 QueueListener，把多进程日志统一写文件+控制台。
    """
    global _log_queue, _listener
    _log_queue = queue

    os.makedirs(log_dir, exist_ok=True)

    file_handler = TimedRotatingFileHandler(
        filename=os.path.join(log_dir, f"{name}.log"),
        when="D",
        interval=1,
        backupCount=LOG_BACKUP_COUNT,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(processName)s] %(message)s"
    )
    file_handler.setFormatter(file_formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_formatter = ColoredFormatter(
        "%(log_color)s[%(asctime)s] [%(levelname)s] [%(processName)s] %(message)s%(reset)s"
    )
    console_handler.setFormatter(console_formatter)

    _listener = QueueListener(queue, file_handler, console_handler, respect_handler_level=True)
    _listener.start()


def stop_log_listener():
    global _listener
    if _listener:
        try:
            _listener.stop()
        finally:
            _listener = None


def set_worker_log_queue(queue):
    """
    子进程 bootstrap 调用：把队列塞进全局变量。
    关键：要刷新缓存 logger 的 handler，让之前 get_logger 的也能切到 QueueHandler。
    """
    global _log_queue
    _log_queue = queue
    _rebind_all_cached_loggers()


def _rebind_all_cached_loggers():
    for name, logger in _logger_cache.items():
        _configure_logger(logger)


def get_logger(name: str, level=logging.INFO) -> logging.Logger:
    """
    任何进程都可调用：
    - 有 _log_queue：用 QueueHandler 把日志发到主进程
    - 无 _log_queue：本地文件 + 控制台（debug 或单进程模式）
    """
    logger = _logger_cache.get(name)
    if logger is None:
        logger = logging.getLogger(name)
        _logger_cache[name] = logger

    logger.setLevel(level)
    logger.propagate = False

    _configure_logger(logger, level=level)
    return logger


def _configure_logger(logger: logging.Logger, level=logging.INFO):
    """
    关键：每次都根据 _log_queue 的状态配置 handler，避免“先 get_logger 后 set_queue”的旧 handler 问题。
    """
    logger.handlers.clear()

    if _log_queue:
        qh = QueueHandler(_log_queue)
        qh.setLevel(level)
        logger.addHandler(qh)
        return

    # fallback: 本地写文件+控制台（一般只用于没启 listener 的调试）
    os.makedirs(LOG_DIR, exist_ok=True)

    file_handler = logging.FileHandler(os.path.join(LOG_DIR, f"{logger.name}.log"), encoding="utf-8")
    file_handler.setLevel(level)
    file_handler.setFormatter(logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s"))
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(ColoredFormatter(
        "%(log_color)s[%(asctime)s] [%(levelname)s] %(message)s%(reset)s"
    ))
    logger.addHandler(console_handler)

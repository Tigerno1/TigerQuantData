
from abc import ABC, abstractmethod
from typing import List, Dict, Callable, Optional, Union
from copy import deepcopy
from tiger_api.cleaners.context import CleaningContext
from tiger_api.utils.data_converter import DataConverter


class BaseLoggingMixin:
    _logger = None

    @property
    def logger(self):
        if self._logger is None:
            from tiger_api.logger import get_logger
            self._logger = get_logger(f"{self.__class__.__module__}.{self.__class__.__name__}")
        return self._logger

class RuleApplier(BaseLoggingMixin):
    def __init__(
        self,
        add_fields: dict = None,
        delete_fields: list = None,
        duplicate_fields: dict = None,
        update_fields: dict = None,
        rename_fields: dict = None,
        custom_rules: dict = None,
    ):
        self.add_fields = add_fields or {}
        self.delete_fields = delete_fields or []
        self.duplicate_fields = duplicate_fields or {}
        self.update_fields = update_fields or {}
        self.rename_fields = rename_fields or {}
        self.custom_rules = custom_rules or {}

    def apply(self, record: dict) -> dict:
        # Add fields
        for k, v in self.add_fields.items():
            record.setdefault(k, v)

        # Update fields
        for k, v in self.update_fields.items():
            if k in record:
                record[k] = v

        # Rename fields
        for old_k, new_k in self.rename_fields.items():
            if old_k in record:
                record[new_k] = record.pop(old_k)

        # Duplicate fields
        for src_k, dst_k in self.duplicate_fields.items():
            if src_k in record:
                record[dst_k] = record[src_k]

        # Delete fields
        for k in self.delete_fields:
            record.pop(k, None)

        # Custom rules
        for k, func in self.custom_rules.items():
            if k in record:
                try:
                    record[k] = func(record[k])
                except Exception as e:
                    self.logger.warning(f"Custom rule for field '{k}' failed: {e}")

        return record


class FormatApplier(BaseLoggingMixin):
    def __init__(
        self,
        float_fields: Optional[List[str]] = None,
        int_fields: Optional[List[str]] = None,
        str_fields: Optional[List[str]] = None,
        funcs: Optional[List[Callable[[str, any], any]]] = None,
        func_fields: Optional[List[List[str]]] = None
    ):
        self.float_fields = set(float_fields or [])
        self.int_fields = set(int_fields or [])
        self.str_fields = set(str_fields or [])

        # 构建字段 → 函数 映射
        self.func_map = {}
        if funcs and func_fields:
            if len(funcs) != len(func_fields):
                raise ValueError("Length of `func` and `func_field` must match.")
            for f, fields in zip(funcs, func_fields):
                for field in fields:
                    self.func_map[field] = f

    def _convert_value(self, field: str, value):
        try:
            # 优先使用自定义函数
            if field in self.func_map:
                return self.func_map[field](field, value)

            str_val = str(value).replace(",", "")

            if field in self.float_fields:
                return float(str_val)
            elif field in self.int_fields:
                # 避免 NaN 转 int 报错
                float_val = float(str_val)
                if not float_val == float_val:  # NaN 检测
                    return None
                return int(float_val)
            elif field in self.str_fields:
                return str(value)

            return value

        except Exception as e:
            # self.logger.warning(
            #     f"[FormatApplier] Failed to convert field '{field}' with value '{value}': {e}"
            # )
            return None

    def apply(self, record: dict) -> dict:
        if not isinstance(record, dict):
            self.logger.warning(f"[FormatApplier] Expected dict, got {type(record)}")
            return {}

        all_fields = self.float_fields | self.int_fields | self.str_fields | set(self.func_map.keys())
        target_fields = set(record.keys()) & all_fields

        for field in target_fields:
            original = record.get(field)
            converted = self._convert_value(field, original)
            record[field] = converted

            if converted is None and original not in [None, ""]:
                self.logger.debug(f"[FormatApplier] Field '{field}' conversion resulted in None. Original: {original}")

        return record




class Cleaner(BaseLoggingMixin, ABC):
    exchange: str = None
    code_field: str = None 
    date_field: str = None
    id_fields: List[str] = []
    field_mappings: Dict[str, str] = {}  # 输入字段 -> 模型字段名
    format_applier: Optional['FormatApplier'] = None
    rule_applier: Optional['RuleApplier'] = None
    context: Optional['CleaningContext'] = None

    def __init__(self, enabled=True):
        self.enabled = enabled
        self.context = None

    def set_context(self, context: 'CleaningContext'):
        """
        设置共享的上下文对象。
        """
        self.context = context

    @abstractmethod
    def clean(self, data: Union[dict, list], context=None) -> Optional[dict]:
        pass

    def before_custom(self, data: dict) -> dict:
        return data

    def after_custom(self, data: dict) -> dict:
        return data
    
    # def set_context(self, context: Union['CleaningContext', dict]):
    #     if isinstance(context, dict):
    #         self.context = CleaningContext(context)
    #     elif isinstance(context, CleaningContext):
    #         self.context = context
    #     else:
    #         raise TypeError("Context must be a CleaningContext or dict.")
    
    def enrich_standard_fields(self, data: dict) -> dict:
        """
        提取并标准化 code、date_、id 字段。
        """

        # 处理 code
        if not data:
            self.logger.warning("Data is empty, cannot enrich standard fields.")
            return {}
       
        if "code" not in data:
            code = data.get(self.code_field) or self.context.get_code()
            if code is not None:
                data["code"] = code
            else:
                self.logger.debug(f"Code field '{self.code_field}' not found in data")

        # 统一处理 exchange（供 date_ 使用）
        exchange = data.get("exchange") or self.context.get_exchange()
        # 处理 date_
        if "date_" not in data and self.date_field:
            raw_date = data.get(self.date_field)
            if raw_date:
                try:
                    data["date_"] = DataConverter.generate_date_(raw_date, exchange)
                except Exception as e:
                    self.logger.warning(
                        f"Date parsing failed for field '{self.date_field}' with value '{raw_date}' and exchange '{exchange}': {e}"
                    )
            else:
                self.logger.debug(f"Date field '{self.date_field}' not found or empty in data")

        # 处理 id
        if "id" not in data and self.id_fields:
            try:
                values = [data.get(field) for field in self.id_fields]
                if all(v is not None for v in values):
                    str_values = [str(v) for v in values]
                    data["id"] = DataConverter.generate_id(*str_values)
                else:
                    self.logger.debug(
                        f"ID generation skipped: one or more id_fields {self.id_fields} missing in data"
                    )
            except Exception as e:
                self.logger.warning(f"ID generation failed: {e}")

        return data

    def apply_field_mapping(self, record: dict) -> dict:
        
        return {self.field_mappings.get(k, k): v for k, v in record.items()}

    def validate(self, data):
        if isinstance(data, (dict, list)):
            return True
        self.logger.warning(f"[{self.__class__.__name__}] Invalid input type: {type(data)}. Expected dict or list.")
        return False

    def clean_dict_data(self, data: dict, context: dict=None) -> Optional[Dict]:
        try:
            if not isinstance(data, dict):
                self.logger.warning(f"[{self.__class__.__name__}] Expected dict, got {type(data)}")
                return None
            
            # 设置或更新上下文
            if self.context is None:
                self.context = CleaningContext()
            
            data_new = data.copy()  # 确保不修改原始数据
            data_new.update(context or {})  # 合并外部上下文

            data_new = self.before_custom(data_new)

            
            # 字段映射
            if self.field_mappings:
                data_new = self.apply_field_mapping(data_new)

            # code/id/date 标准字段处理
            data_new = self.enrich_standard_fields(data_new)
            
            # 格式转换
            if self.format_applier:
                try:
                    data_new = self.format_applier.apply(data_new)
                except Exception as e:
                    self.logger.warning(f"[{self.__class__.__name__}] FormatApplier failed: {e}")

            # 规则应用
            if self.rule_applier:
                try:
                    data_new = self.rule_applier.apply(data_new)
                except Exception as e:
                    self.logger.warning(f"[{self.__class__.__name__}] RuleApplier failed: {e}")

            # key 转为 kebab-case
            data = {
                DataConverter.to_lowercase_hyphen(k): v
                for k, v in data_new.items()
            }

            data = self.after_custom(data_new)

            return data_new if data_new.get("id") else None

        except Exception as e:
            self.logger.error(f"Error cleaning dict data: {e}", exc_info=True)
            return None


    def clean_list_data(self, data: List, context: Optional[dict] = None) -> Optional[List[Dict]]:
        try:
            if isinstance(data, dict):
                records = list(data.values())
            elif isinstance(data, list):
                records = data
            else:
                self.logger.warning(f"[{self.__class__.__name__}] Expected list or dict, got {type(data)}")
                return None

            result = []
            for item in records:
                if isinstance(item, dict):
                    cleaned = self.clean_dict_data(item, context=context)
                    if cleaned:
                        result.append(cleaned)

            return result if result else None

        except Exception as e:
            self.logger.error(f"Error cleaning list data: {e}", exc_info=True)
            return None
        
class MultiDictCleaner(Cleaner):
    rule_applier_map = None
    format_applier_map = None
    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(enabled)
        self.sections = sections or {}
    
    @staticmethod
    def get_content(data, key_list):
        try:
            for key in key_list:
                if not isinstance(data, dict):
                    return None
                data = data.get(key)
                if data is None:
                    return None
            return data
        except Exception as e:
            return None

    def clean(self, data: dict, context=None) -> Optional[dict]:
        if not self.validate(data):
            return None  # ⬅️ 建议显式返回 None，保持返回类型一致性

        new_data = {}

        for new_key, old_key in self.sections.items():
            # 设置当前 section 对应的 applier
            if self.rule_applier_map:
                self.rule_applier = self.rule_applier_map.get(new_key)
            if self.format_applier_map:
                self.format_applier = self.format_applier_map.get(new_key)

            section_data = self.get_content(data, old_key)
            if not section_data:
                continue  # ⬅️ 跳过 None、{}、[] 等无效值
            cleaned = self.clean_dict_data(section_data, context=context)
            if cleaned:
                new_data[new_key] = cleaned

        return new_data if new_data else None


class MultiListCleaner(Cleaner):
    rule_applier_map = None
    format_applier_map = None
    
    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(enabled)
        self.sections = sections or {}


    @staticmethod
    def get_content(data, key_list):
        for key in key_list:
            if not isinstance(data, dict):
                return None
            data = data.get(key)
            if data is None:
                return None
        return data

    def clean(self, data: dict, context=None) -> dict:
        if not self.validate(data):
            return {}

        new_data = {}
        for new_key, old_key in self.sections.items():
            if self.rule_applier_map:
                self.rule_applier = self.rule_applier_map.get(new_key)
            if self.format_applier_map:
                self.format_applier = self.format_applier_map.get(new_key)

            section_data = self.get_content(data, old_key)

            if not section_data:  # None 或空字典都跳过
                continue

            cleaned = self.clean_list_data(section_data, context=context)
            
            if cleaned: 
                new_data[new_key] = cleaned
        return new_data


class Pipeline(BaseLoggingMixin):
    def __init__(self, cleaners: List[Cleaner] = None):
        self.steps = cleaners or []

    def add_step(self, cleaner: Cleaner):
        self.steps.append(cleaner)

    def run(self, data: Union[dict, list], context=None) -> dict:
        for cleaner in self.steps:
            result = cleaner.clean(data, context=context)
            if result is None or not result:
                self.logger.info(f"Pipeline exited early due to empty result from cleaner: {cleaner.__class__.__name__}")
                continue
            data = result
        return data

class AggregatePipline(BaseLoggingMixin):
    context: Optional['CleaningContext'] = None
    def __init__(self, cleaners: List['Cleaner'] = None, inject_fields: dict = None):
        """
        :param cleaners: 清洗步骤列表
        :param inject_fields: 字段 → 值，例如 {'exchange': 'NASDAQ', 'date': '2024-01-01'}
        """
        self.steps = cleaners or []
        self.context = CleaningContext()
        if inject_fields:
            self.context.update(inject_fields)

    def add_step(self, cleaner: 'Cleaner'):
        self.steps.append(cleaner)
        
    def clean(self, data: Union[dict, list], context=None) -> Optional[Dict]:
        # 使用外部 context 覆盖已有 context（仅合并 key，不替换对象）
        if context:
            self.context.update(context or {})


        aggregated_results = {}

        for cleaner in self.steps:
            cleaner.set_context(self.context)  # 确保每个 cleaner 都使用共享的 context
            try:
                result = cleaner.clean(data)

                if not result:
                    self.logger.info(f"Cleaner returned empty result and was skipped: {cleaner.__class__.__name__}")
                    continue

                if isinstance(result, dict):
                    aggregated_results.update(result)
                else:
                    self.logger.warning(f"Cleaner {cleaner.__class__.__name__} returned non-dict result and was ignored.")

            except Exception as e:
                self.logger.error(f"Cleaner {cleaner.__class__.__name__} raised an error: {e}", exc_info=True)
                continue  # 保证流程不中断

        return aggregated_results or None


# class TypeBasedDispatcher:
#     def __init__(self):
#         self.pipelines = {}

#     def register_pipeline(self, data_type: type, pipeline: Pipeline):
#         if data_type not in self.pipelines:
#             self.pipelines[data_type] = []
#         self.pipelines[data_type].append(pipeline)

#     def execute(self, data: Union[dict, list], *args, **kwargs) -> dict:
#         data_type = type(data)
#         if data_type in self.pipelines:
#             combined_result = {}
#             for pipeline in self.pipelines[data_type]:
#                 result = pipeline.run(data, *args, **kwargs)
#                 combined_result.update(result)
#             return combined_result
#         else:
#             raise ValueError(f"No pipeline registered for data type: {data_type}")
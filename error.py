class ErrorCollector:
    def __init__(self):
        self.errors = []

    def add(self, *, field: str, value: any, message: str, source: str = "", context: dict = None):
        """
        添加一条结构化错误记录
        """
        self.errors.append({
            "field": field,
            "value": value,
            "message": message,
            "source": source,
            "context": context or {}
        })

    def clear(self):
        """清空所有错误记录"""
        self.errors.clear()

    def has_errors(self) -> bool:
        """是否包含错误"""
        return bool(self.errors)

    def get_all(self) -> list:
        """获取所有错误副本"""
        return self.errors[:]

    def dump(self) -> list:
        """获取并清空错误记录"""
        result = self.errors[:]
        self.clear()
        return result

import traceback

import traceback
from typing import Any, Optional, List


def safe_get(
    data: dict,
    path: List[str],
    error_collector,
    *,
    field_name: str,
    source_class: str,
    default: Optional[Any] = None
) -> Optional[Any]:
    """
    从嵌套字典中安全获取指定路径的值，失败则记录结构化错误并返回 default。

    :param data: 原始嵌套字典
    :param path: 字段路径，例如 ["General", "UpdatedAt"]
    :param error_collector: ErrorCollector 实例
    :param field_name: 要获取的字段逻辑名（用于报错记录）
    :param source_class: 错误来源类名（一般为 self.__class__.__name__）
    :param default: 获取失败时的默认值（默认 None）
    :return: 获取到的值，或 default
    """
    current = data
    try:
        for key in path:
            current = current[key]
        return current
    except Exception as e:
        error_collector.add(
            field=field_name,
            value=None,
            message=f"Missing path {'.'.join(path)}: {str(e)}",
            source=source_class,
            context={
                "path": path,
                "traceback": traceback.format_exc()
            }
        )
        return default

class CleaningContext:
    def __init__(self, base: dict = None):
        self._data = base.copy() if base else{}

    def update(self, data: dict):
        self._data.update(data)

    def get(self, key: str, default=None):
        return self._data.get(key, default)

    def get_code(self):
        return self._data.get("code")
    
    def get_date_(self):
        return self._data.get("date_")

    def get_exchange(self):
        return self._data.get("exchange")

    def get_all(self) -> dict:
        return self._data.copy()
    
    def merge(self, external: dict) -> dict:
        """返回合并后的上下文（优先使用 external）"""
        merged = self.get_all()
        merged.update(external or {})
        return merged

    def __getitem__(self, key):
        return self._data[key]

    def __contains__(self, key):
        return key in self._data
    
    def __repr__(self):
        return f"<CleaningContext: {self._data}>"

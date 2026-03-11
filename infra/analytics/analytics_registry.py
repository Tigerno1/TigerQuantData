from registry.table_registry import TableRegistry

class AnalyticsRegistry:
    _datasets: dict[str, AnalyticsDatasetEntry] = {}

    @classmethod
    def build(cls):
        cls._datasets.clear()

        for relation_name, meta in TableRegistry.all():
            if getattr(meta, "category", None) != "analytics":
                continue

            key = f"{meta.provider}.{meta.region}.{meta.sec_type}.{meta.freq}.{meta.name}"

            parquet_glob = (
                f"parquet/{meta.provider}/"
                f"{meta.region}/"
                f"{meta.sec_type}/"
                f"{meta.freq}/"
                f"{meta.name}/"
                f"version=*/**/*.parquet"
            )

            cls._datasets[key] = AnalyticsDatasetEntry(
                key=key,
                relation_name=relation_name,   # = table_name / view_name
                meta=meta,
                parquet_glob=parquet_glob,
            )

    @classmethod
    def get(cls, key: str) -> AnalyticsDatasetEntry:
        return cls._datasets[key]

    @classmethod
    def all(cls):
        return cls._datasets.values()

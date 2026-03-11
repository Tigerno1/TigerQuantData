"""Base classes for SimFin recorders adapted from zvt_simfin_api.

These classes subclass the generic ``Recorder`` in ``tiger_api/recorders/recorder.py``
and provide helpers for talking to the SimFin REST API using the official
``simfin`` package.  Only minimal functionality is included here; more
methods can be ported from the original project as needed.
"""

import simfin as sf
from typing import Iterator, Tuple

from tiger_api.recorders.recorder import Recorder


class BaseSimFinRecorder(Recorder):
    """Common support for downloading SimFin datasets.

    Subclasses should define ``provider`` and ``data_schema`` attributes
    and implement ``get_data_map`` to translate SimFin column names into
    the ORM schema fields.
    """

    refresh_days = 3

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        sf.set_data_dir("~/simfin_data/")
        sf.set_api_key(api_key="")  # TODO: configure via settings

    def get_data_from_simfin(self) -> Iterator[Tuple[str, "pd.DataFrame"]]:
        """Yield (dataset_name, dataframe) pairs for configured datasets."""
        if self.datasets:
            for dataset in self.datasets:
                df = sf.load(
                    dataset=dataset,
                    variant=self.variant,
                    market=self.market,
                    refresh_days=self.refresh_days,
                )
                yield dataset, df

    def get_data_map(self):
        raise NotImplementedError

    # helper utilities from the original project can be reimplemented here.

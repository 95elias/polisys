from pathlib import Path


class Storage:

    METRICS = Path("metrics")
    CONFIG = Path("config")

    def __init__(self) -> None:

        self._dirs = [self.METRICS, self.CONFIG]

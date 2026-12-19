"""Load and summarize reef aquarium water measurements."""

import csv
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


# General reference ranges, not species-specific care advice.
RANGES = {
    "temperature_c": (24.0, 27.0),
    "salinity_ppt": (34.0, 36.0),
    "ph": (8.0, 8.4),
}


@dataclass(frozen=True)
class Reading:
    parameter: str
    value: float

    def __post_init__(self) -> None:
        if self.parameter not in RANGES:
            raise ValueError(f"Unknown parameter: {self.parameter}")
        if not math.isfinite(self.value):
            raise ValueError("Measurement must be finite")


def load_csv(path: str | Path) -> list[Reading]:
    """Read parameter,value columns; reject invalid rows with line numbers."""
    readings = []
    with Path(path).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"parameter", "value"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires parameter and value columns")
        for row in reader:
            try:
                parameter = (row["parameter"] or "").strip()
                readings.append(Reading(parameter, float(row["value"] or "")))
            except ValueError as exc:
                raise ValueError(f"Line {reader.line_num}: {exc}") from exc
    return readings


def summarize(readings: Iterable[Reading]) -> dict[str, dict[str, int | float]]:
    """Return statistics for each observed parameter, sorted by name."""
    grouped: dict[str, list[float]] = {}
    for reading in readings:
        grouped.setdefault(reading.parameter, []).append(reading.value)
    result = {}
    for parameter, values in sorted(grouped.items()):
        low, high = RANGES[parameter]
        result[parameter] = {
            "count": len(values),
            "mean": math.fsum(value / len(values) for value in values),
            "min": min(values),
            "max": max(values),
            "outside_range": sum(not low <= value <= high for value in values),
        }
    return result

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class LayerMetadata:
    source: str
    variable: str
    region: str
    date: str
    crs: str
    width: int
    height: int
    spatial_resolution: str
    temporal_resolution: str
    processing_version: str
    quality: str
    quality_flag: str
    missing_fraction: float
    cloud_percentage: float | None = None
    provider_mode: str = "sample"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)

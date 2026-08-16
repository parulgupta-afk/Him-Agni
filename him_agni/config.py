from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class BBox:
    min_lat: float
    max_lat: float
    min_lon: float
    max_lon: float


@dataclass(frozen=True)
class GridConfig:
    width: int
    height: int


@dataclass(frozen=True)
class RegionConfig:
    name: str
    display_name: str
    crs: str
    bbox: BBox


@dataclass(frozen=True)
class ProcessingConfig:
    temporal_resolution: str
    processing_version: str
    default_date: str
    provider_mode: str


@dataclass(frozen=True)
class QualityConfig:
    max_missing_fraction: float
    max_cloud_percentage: float


@dataclass(frozen=True)
class AppConfig:
    region: RegionConfig
    grid: GridConfig
    processing: ProcessingConfig
    quality: QualityConfig


def load_config(path: str | Path = "config/regions.yaml") -> AppConfig:
    with Path(path).open("r", encoding="utf-8") as f:
        raw: dict[str, Any] = yaml.safe_load(f)

    bbox = BBox(**raw["region"]["bbox"])
    region = RegionConfig(
        name=raw["region"]["name"],
        display_name=raw["region"]["display_name"],
        crs=raw["region"]["crs"],
        bbox=bbox,
    )
    return AppConfig(
        region=region,
        grid=GridConfig(**raw["grid"]),
        processing=ProcessingConfig(**raw["processing"]),
        quality=QualityConfig(**raw["quality"]),
    )

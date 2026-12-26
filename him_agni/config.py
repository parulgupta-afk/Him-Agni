from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class BBox:
    min_lat: float
    max_lat: float
    min_lon: float
    max_lon: float

    def __post_init__(self) -> None:
        if self.min_lat >= self.max_lat or self.min_lon >= self.max_lon:
            raise ValueError("Invalid bbox: min coordinates must be less than max coordinates")


@dataclass(frozen=True)
class RegionConfig:
    name: str
    display_name: str
    crs: str
    bbox: BBox


@dataclass(frozen=True)
class GridConfig:
    width: int
    height: int
    crs: str

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Grid width and height must be positive integers")


@dataclass(frozen=True)
class ProcessingConfig:
    temporal_resolution: str
    processing_version: str
    default_date: str
    provider_mode: str
    gee_project: str | None


@dataclass(frozen=True)
class QualityConfig:
    max_cloud_percentage: float
    valid_fraction_minimum: float

    def __post_init__(self) -> None:
        if not (0.0 <= self.valid_fraction_minimum <= 1.0):
            raise ValueError("valid_fraction_minimum must be between 0.0 and 1.0")

    @property
    def max_missing_fraction(self) -> float:
        return 1.0 - self.valid_fraction_minimum


@dataclass(frozen=True)
class PathsConfig:
    output_dir: str
    sample_dir: str


@dataclass(frozen=True)
class AppConfig:
    region: RegionConfig
    grid: GridConfig
    processing: ProcessingConfig
    quality: QualityConfig
    paths: PathsConfig


def load_config(path: str = "config/regions.yaml") -> AppConfig:
    config_path = ROOT / path

    with open(config_path, "r", encoding="utf-8") as f:
        raw: dict[str, Any] = yaml.safe_load(f)

    region = raw["region"]
    bbox = region["bbox"]
    grid = raw["grid"]
    processing = raw["processing"]
    quality = raw["quality"]
    paths = raw["paths"]

    return AppConfig(
        region=RegionConfig(
            name=region["name"],
            display_name=region["display_name"],
            crs=region["crs"],
            bbox=BBox(
                min_lat=float(bbox["min_lat"]),
                max_lat=float(bbox["max_lat"]),
                min_lon=float(bbox["min_lon"]),
                max_lon=float(bbox["max_lon"]),
            ),
        ),
        grid=GridConfig(
            width=int(grid["width"]),
            height=int(grid["height"]),
            crs=grid["crs"],
        ),
        processing=ProcessingConfig(
            temporal_resolution=processing["temporal_resolution"],
            processing_version=processing["processing_version"],
            default_date=str(processing["default_date"]),
            provider_mode=processing["provider_mode"],
            gee_project=processing.get("gee_project"),
        ),
        quality=QualityConfig(
            max_cloud_percentage=float(quality["max_cloud_percentage"]),
            valid_fraction_minimum=float(quality["valid_fraction_minimum"]),
        ),
        paths=PathsConfig(
            output_dir=paths["output_dir"],
            sample_dir=paths["sample_dir"],
        ),
    )

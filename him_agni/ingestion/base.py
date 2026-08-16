from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path
from typing import Protocol

import numpy as np

from him_agni.config import AppConfig
from him_agni.grid import Grid, make_grid
from him_agni.io import save_array, save_json
from him_agni.metadata import LayerMetadata
from him_agni.quality.checks import missing_fraction, quality_flag


@dataclass(frozen=True)
class LayerOutput:
    variable: str
    array_path: Path
    metadata_path: Path


class IngestionJob(Protocol):
    source: str

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        ...


class SampleIngestionJob:
    source = "sample"
    spatial_resolution = "standardized_128_grid"

    def __init__(self, config: AppConfig) -> None:
        self.config = config
        self.grid: Grid = make_grid(config.region.bbox, config.grid)

    def _write_layer(
        self,
        output_root: Path,
        date: str,
        source: str,
        variable: str,
        array: np.ndarray,
        cloud_percentage: float | None = None,
    ) -> LayerOutput:
        processed_dir = output_root / "processed" / source.lower() / variable
        metadata_dir = output_root / "metadata" / source.lower()
        array_path = save_array(processed_dir / f"{date}.npy", array.astype("float32"))
        flag = quality_flag(variable, array, self.config.quality.max_missing_fraction)
        metadata = LayerMetadata(
            source=source,
            variable=variable,
            region=self.config.region.name,
            date=date,
            crs=self.config.region.crs,
            width=self.config.grid.width,
            height=self.config.grid.height,
            spatial_resolution=self.spatial_resolution,
            temporal_resolution=self.config.processing.temporal_resolution,
            processing_version=self.config.processing.processing_version,
            quality="PASS" if flag == "GOOD" else "FAIL",
            quality_flag=flag,
            missing_fraction=missing_fraction(array),
            cloud_percentage=cloud_percentage,
            provider_mode=self.config.processing.provider_mode,
        )
        metadata_path = save_json(metadata_dir / f"{date}_{variable}.json", metadata.to_dict())
        return LayerOutput(variable=variable, array_path=array_path, metadata_path=metadata_path)

    def _rng(self, date: str, salt: str) -> np.random.Generator:
        seed_text = f"{date}:{salt}:{self.config.region.name}".encode("utf-8")
        seed = int.from_bytes(hashlib.sha256(seed_text).digest()[:8], "big") % (2**32)
        return np.random.default_rng(seed)

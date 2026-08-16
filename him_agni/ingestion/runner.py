from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from him_agni.config import AppConfig
from him_agni.ingestion.base import IngestionJob, LayerOutput
from him_agni.ingestion.cpcb import CpcbJob
from him_agni.ingestion.dem import DemJob
from him_agni.ingestion.fires import FireJob
from him_agni.ingestion.sentinel1 import Sentinel1Job
from him_agni.ingestion.sentinel2 import Sentinel2Job
from him_agni.ingestion.sentinel5p import Sentinel5PJob
from him_agni.ingestion.weather import WeatherJob


@dataclass(frozen=True)
class JobResult:
    job: str
    status: str
    outputs: list[LayerOutput]
    error: str | None = None


def build_jobs(config: AppConfig) -> list[IngestionJob]:
    return [
        Sentinel2Job(config),
        Sentinel1Job(config),
        Sentinel5PJob(config),
        FireJob(config),
        WeatherJob(config),
        DemJob(config),
        CpcbJob(config),
    ]


def run_jobs(config: AppConfig, date: str, output_root: Path) -> list[JobResult]:
    results: list[JobResult] = []
    for job in build_jobs(config):
        try:
            outputs = job.run(date, output_root)
            results.append(JobResult(job=job.source, status="SUCCESS", outputs=outputs))
        except Exception as exc:  # pragma: no cover - exercised by integration failures.
            results.append(JobResult(job=job.source, status="FAILED", outputs=[], error=str(exc)))
    return results

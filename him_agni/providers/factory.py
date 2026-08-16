from .sample import SampleProvider
from .gee import GEEProvider


def build_providers(cfg):
    mode = cfg.processing.provider_mode.lower()
    if mode == "sample":
        return [SampleProvider()]
    if mode == "gee":
        return [GEEProvider()]
    raise ValueError(f"Unsupported provider_mode: {mode}")

from .sample import SampleProvider
from .gee import GEEProvider

def build_providers(cfg):
    mode = cfg["processing"].get("provider_mode", "sample").lower()
    if mode == "sample":
        return [SampleProvider()]
    if mode == "gee":
        return [GEEProvider()]
    raise ValueError(f"Unsupported provider_mode: {mode}")

from dataclasses import replace

import pytest

from him_agni.config import load_config
from him_agni.providers.factory import build_providers
from him_agni.providers.gee import GEEProvider
from him_agni.providers.sample import SampleProvider


def test_build_providers_normalizes_mode():
    cfg = load_config()
    sample_cfg = replace(cfg, processing=replace(cfg.processing, provider_mode="  SAMPLE "))
    gee_cfg = replace(cfg, processing=replace(cfg.processing, provider_mode="GEE"))

    assert isinstance(build_providers(sample_cfg)[0], SampleProvider)
    assert isinstance(build_providers(gee_cfg)[0], GEEProvider)


def test_build_providers_rejects_unknown_mode():
    cfg = load_config()
    bad_cfg = replace(cfg, processing=replace(cfg.processing, provider_mode="unknown"))
    with pytest.raises(ValueError, match="Unsupported provider_mode"):
        build_providers(bad_cfg)

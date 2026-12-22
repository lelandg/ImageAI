"""Per-model settings must be found for IDs that contain a dot."""

import pytest

from core.video.config import VideoConfig


@pytest.mark.parametrize("section, getter", [
    ("veo_settings", "get_veo_model_config"),
    ("omni_settings", "get_omni_model_config"),
])
def test_every_default_model_has_reachable_settings(tmp_path, section, getter):
    cfg = VideoConfig(tmp_path / "video_config.json")
    models = VideoConfig.DEFAULT_CONFIG[section]["models"]
    assert models
    for model_id, settings in models.items():
        assert getattr(cfg, getter)(model_id) == settings
    assert getattr(cfg, getter)("no-such-model") == {}

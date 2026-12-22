"""
Video feature configuration management.
"""

from pathlib import Path
from typing import Dict, Any, Optional
import copy
import json
import logging
from core.llm_models import format_provider_dict


class VideoConfig:
    """Configuration for video features"""
    
    DEFAULT_CONFIG = {
        "enabled": True,
        # None means "follow the Video storage root". Only an explicit user
        # choice is stored here. See get_projects_dir().
        "video_projects_dir": None,
        "default_video_provider": "slideshow",  # "slideshow", "veo", or "omni"
        "veo_model": "veo-3.1-generate-001",  # Default Veo model (post June 30 2026 GA)
        "ffmpeg_path": "ffmpeg",  # Auto-detect or user-specified
        "cache_size_mb": 5000,  # Max cache size in MB
        "concurrent_images": 3,  # Max parallel image generations
        "default_aspect_ratio": "16:9",
        "default_resolution": "1080p",
        "default_fps": 24,
        "default_transition_duration": 0.5,  # seconds
        "enable_ken_burns": True,  # Pan/zoom effect for slideshows
        "default_scene_duration": 4.0,  # seconds
        "timing_presets": {
            "fast": 2.5,  # seconds per scene
            "medium": 4.0,
            "slow": 6.0
        },
        "llm_providers": format_provider_dict(),  # Now centralized in core.llm_models
        "veo_settings": {
            "models": {
                "veo-3.1-generate-001": {
                    "duration": 8,
                    "fps": 24,
                    "resolutions": ["720p", "1080p"],
                    "aspect_ratios": ["16:9", "9:16", "1:1"],
                    "has_audio": True
                },
                "veo-3.1-fast-generate-001": {
                    "duration": 8,
                    "fps": 24,
                    "resolutions": ["720p"],
                    "aspect_ratios": ["16:9", "9:16"],
                    "has_audio": True
                }
            },
            "person_generation_options": ["dont_allow", "allow"],
            "default_person_generation": "dont_allow",
            "retention_days": 2,  # Server retention period
            "polling_interval": 10,  # seconds between status checks
            "timeout": 600  # Maximum wait time in seconds
        },
        "omni_settings": {
            # Gemini Omni video generation via the Interactions API.
            "models": {
                "gemini-omni-1.2-flash": {
                    "fps": 24,
                    "resolution": "720p",
                    "duration_range": [3, 10],
                    "aspect_ratios": ["16:9", "9:16"],
                    "has_audio": True,
                    "supports_conversational_edit": True
                }
            },
            "polling_interval": 10,  # seconds between Interaction status polls
            "timeout": 600  # Maximum wait time in seconds
        },
        "export_settings": {
            "video_codec": "libx264",
            "audio_codec": "aac",
            "preset": "medium",  # FFmpeg preset: ultrafast, fast, medium, slow
            "crf": 23,  # Quality (0-51, lower is better)
            "audio_bitrate": "192k"
        }
    }

    # Legacy Veo model IDs that Google Cloud is discontinuing on 2026-06-30.
    # Any saved user config referencing these must be rewritten at load time.
    _LEGACY_VEO_MIGRATION = {
        "veo-3.0-generate-001": "veo-3.1-generate-001",
        "veo-3.0-fast-generate-001": "veo-3.1-fast-generate-001",
        "veo-2.0-generate-001": "veo-3.1-generate-001",
    }

    def __init__(self, config_file: Optional[Path] = None):
        """
        Initialize video configuration.
        
        Args:
            config_file: Path to configuration file. If None, uses default location.
        """
        self.logger = logging.getLogger(__name__)
        
        # Determine config file location
        if config_file is None:
            from core.paths import get_data_paths

            # video_config.json is a settings file, so it lives in the Settings
            # group, not the Video group.
            config_dir = get_data_paths().settings_root()
            config_file = config_dir / 'video_config.json'
        
        self.config_file = config_file
        self.config = copy.deepcopy(self.DEFAULT_CONFIG)

        # video_projects_dir stays None unless the user chose a directory. The
        # default resolves through DataPaths at read time, so a Video-group
        # move takes effect without rewriting this file.

        # Load existing config if available
        self.load()

    def _default_projects_dir(self) -> Path:
        """Return the projects directory under the current Video root."""
        from core.paths import get_data_paths

        return get_data_paths().video_projects()

    def _auto_projects_dirs(self) -> set:
        """Return every path that is a derived default, not a user choice.

        Older builds wrote the derived default into video_config.json. That
        value points at the Settings root, so a Video-only move strands it.
        Treat those paths as "no choice made" and resolve the default again.
        """
        candidates = {
            self._default_projects_dir(),          # current default
            self.config_file.parent / "video_projects",  # legacy: Settings root
        }
        try:
            from core.paths import platform_default_dir

            candidates.add(platform_default_dir() / "video_projects")
        except Exception as exc:  # pragma: no cover - defensive
            self.logger.error(f"Could not resolve the platform default dir: {exc}")
        return candidates

    def _normalize_projects_dir(self) -> None:
        """Drop a saved projects dir that is only a stale derived default."""
        configured = self.config.get("video_projects_dir")
        if not configured:
            self.config["video_projects_dir"] = None
            return

        try:
            configured_path = Path(configured)
        except (TypeError, ValueError) as exc:
            self.logger.error(
                f"Invalid video_projects_dir {configured!r}: {exc}. "
                f"Falling back to the Video storage root."
            )
            self.config["video_projects_dir"] = None
            return

        if configured_path in self._auto_projects_dirs():
            self.logger.info(
                f"video_projects_dir '{configured_path}' is a derived default, "
                f"not a user choice. Resolving it through the Video storage root."
            )
            self.config["video_projects_dir"] = None

    def _migrate_legacy_models(self) -> None:
        """Rewrite legacy Veo model IDs in self.config to their GA replacements.

        Called from load() so any user config saved before the 2026-06-30
        GA deprecation continues to work after this code change. The shim
        is idempotent — running it against an already-migrated config is a
        no-op.
        """
        # Coerce saved "sora" default_video_provider to "omni" (Sora removed).
        if self.config.get("default_video_provider") == "sora":
            self.logger.info(
                "Migrating legacy default_video_provider 'sora' -> 'omni' "
                "(OpenAI Sora provider has been removed)"
            )
            self.config["default_video_provider"] = "omni"

        legacy_default = self.config.get("veo_model")
        if legacy_default in self._LEGACY_VEO_MIGRATION:
            new_default = self._LEGACY_VEO_MIGRATION[legacy_default]
            self.logger.info(
                f"Migrating legacy veo_model '{legacy_default}' -> '{new_default}'"
            )
            self.config["veo_model"] = new_default

        models = self.config.get("veo_settings", {}).get("models")
        if isinstance(models, dict):
            for legacy_id in list(models.keys()):
                if legacy_id in self._LEGACY_VEO_MIGRATION:
                    self.logger.info(
                        f"Dropping legacy veo_settings.models entry '{legacy_id}'"
                    )
                    models.pop(legacy_id)
            # Ensure the GA models are always present after migration
            for ga_id in ("veo-3.1-generate-001", "veo-3.1-fast-generate-001"):
                if ga_id not in models:
                    models[ga_id] = self.DEFAULT_CONFIG["veo_settings"]["models"][ga_id]

    def load(self) -> bool:
        """
        Load configuration from file.
        
        Returns:
            True if config was loaded, False if using defaults
        """
        if not self.config_file.exists():
            self.logger.info(f"No config file found at {self.config_file}, using defaults")
            return False
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                file_config = json.load(f)
            
            # Merge with defaults (file config overrides defaults)
            self._deep_merge(self.config, file_config)

            self._migrate_legacy_models()
            self._normalize_projects_dir()

            self.logger.info(f"Loaded video config from {self.config_file}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to load config: {e}")
            return False
    
    def save(self) -> bool:
        """
        Save configuration to file.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2)
            
            self.logger.info(f"Saved video config to {self.config_file}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save config: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value.
        
        Args:
            key: Configuration key (supports dot notation for nested keys)
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any) -> None:
        """
        Set configuration value.
        
        Args:
            key: Configuration key (supports dot notation for nested keys)
            value: Value to set
        """
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def _deep_merge(self, base: Dict, override: Dict) -> None:
        """
        Deep merge override dictionary into base dictionary.
        
        Args:
            base: Base dictionary (modified in place)
            override: Override dictionary
        """
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value
    
    def validate_ffmpeg(self, auto_install: bool = False) -> bool:
        """
        Check if FFmpeg is available, optionally auto-installing if not.

        Args:
            auto_install: If True, attempt to install imageio-ffmpeg if FFmpeg not found

        Returns:
            True if FFmpeg is available, False otherwise
        """
        from .ffmpeg_utils import ensure_ffmpeg, get_ffmpeg_manager

        available, message = ensure_ffmpeg(auto_install=auto_install)

        if available:
            manager = get_ffmpeg_manager()
            # Update config with detected path
            if manager.ffmpeg_path:
                self.set("ffmpeg_path", manager.ffmpeg_path)
                self.set("ffmpeg_source", manager.source)
                self.save()
            self.logger.info(f"FFmpeg validation: {message}")
            return True
        else:
            self.logger.warning(f"FFmpeg validation failed: {message}")
            return False
    
    def get_veo_model_config(self, model: str) -> Dict[str, Any]:
        """
        Get configuration for a specific Veo model.
        
        Args:
            model: Veo model name
            
        Returns:
            Model configuration dictionary
        """
        # Not a dotted get(): model IDs contain dots ("veo-3.1-...").
        return self.get("veo_settings.models", {}).get(model, {})

    def get_omni_model_config(self, model: str) -> Dict[str, Any]:
        """
        Get configuration for a specific Gemini Omni model.

        Args:
            model: Omni model name

        Returns:
            Model configuration dictionary
        """
        return self.get("omni_settings.models", {}).get(model, {})

    def is_llm_provider_enabled(self, provider: str) -> bool:
        """
        Check if an LLM provider is enabled.
        
        Args:
            provider: Provider name (openai, anthropic, gemini, etc.)
            
        Returns:
            True if enabled, False otherwise
        """
        return self.get(f"llm_providers.{provider}.enabled", False)
    
    def get_llm_models(self, provider: str) -> list:
        """
        Get available models for an LLM provider.
        
        Args:
            provider: Provider name
            
        Returns:
            List of model names
        """
        return self.get(f"llm_providers.{provider}.models", [])
    
    def get_projects_dir(self) -> Path:
        """
        Get the video projects directory path.

        An explicit user choice wins. Otherwise the path resolves through the
        Video storage root, so it follows a Video-group move.

        Returns:
            Path to video projects directory
        """
        configured = self.get("video_projects_dir")
        if configured:
            try:
                return Path(configured)
            except (TypeError, ValueError) as exc:
                self.logger.error(
                    f"Invalid video_projects_dir {configured!r}: {exc}. "
                    f"Falling back to the Video storage root."
                )
        return self._default_projects_dir()

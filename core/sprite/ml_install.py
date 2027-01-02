# core/sprite/ml_install.py
"""Package list for the optional sprite ML backends.

The GUI install dialog (gui/sprite, sub-project 5b) passes ``sprite_ml_packages()``
to ``core.package_installer.PackageInstaller(packages, update_requirements=False)``.
The constants here are the source of truth; ``requirements-sprite-ml.txt`` mirrors
them and a test pins the two together.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import List, Tuple

from core.mediapipe_tasks import MEDIAPIPE_SPEC
REMBG_SPEC = "rembg[cpu]>=2.0.88"                # <2.0.86 pins Pillow<13 (39 advisories); matches requirements-sprite-ml.txt
REMBG_PYTHON = ((3, 11), (3, 15))                # inclusive floor, exclusive ceiling (newest tested + 1)
# "3.11-3.14", for messages. Derived, so no message can disagree with the gate.
# Assumes a 3.x ceiling: (4, 0) would need a different last-version rule.
REMBG_PYTHON_RANGE = "{}.{}-{}.{}".format(*REMBG_PYTHON[0], REMBG_PYTHON[1][0], REMBG_PYTHON[1][1] - 1)
# Transitive security floors, repeated from requirements-security.txt because
# osv-scanner checks requirements-sprite-ml.txt on its own and ignores -c files,
# and the in-app installer passes these specs straight to pip.
SECURITY_FLOOR_SPECS = ("certifi>=2026.11.20", "idna>=3.20", "pillow>=13.1.0")


def python_supports_rembg() -> bool:
    """True when the running Python is inside REMBG_PYTHON.

    rembg itself allows <4.0; the ceiling is the newest version ImageAI was tested on.
    """
    version = tuple(sys.version_info[:2])
    return REMBG_PYTHON[0] <= version < REMBG_PYTHON[1]


def sprite_ml_packages() -> Tuple[List[str], str]:
    """(packages, index_url) for PackageInstaller. index_url "" means PyPI."""
    packages = [MEDIAPIPE_SPEC]
    if python_supports_rembg():
        packages.append(REMBG_SPEC)
    packages.extend(SECURITY_FLOOR_SPECS)
    return packages, ""


def requirements_file() -> Path:
    """The optional-extras file at the repo root (beside requirements.txt)."""
    return Path(__file__).resolve().parents[2] / "requirements-sprite-ml.txt"


def parse_requirements(text: str) -> List[str]:
    """Non-comment, non-blank requirement specs, inline comments stripped."""
    specs: List[str] = []
    for line in text.splitlines():
        spec = line.split("#", 1)[0].strip()
        if spec:
            specs.append(spec)
    return specs

"""response_format conversions for servers that accept only part of OpenAI's set.

No SDK imports here: ``core.llm_params`` uses this module too, and the
adapters load their SDKs lazily (see ``dispatch``).
"""

from __future__ import annotations

from typing import Any, Optional


def lmstudio_response_format(fmt: Optional[Any]) -> Optional[Any]:
    """LM Studio's form of ``fmt``.

    LM Studio answers ``{"type": "json_object"}`` with HTTP 400
    ("'response_format.type' must be 'json_schema' or 'text'"; seen live
    2026-11-28). A json_schema that allows any object is its equivalent.
    Any other value is returned unchanged.
    """
    if isinstance(fmt, dict) and fmt.get("type") == "json_object":
        return {"type": "json_schema",
                "json_schema": {"name": "json_object", "schema": {"type": "object"}}}
    return fmt

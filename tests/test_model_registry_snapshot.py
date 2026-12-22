"""The bundled registry snapshot and the code that reads it must agree.

A family name the registry does not publish makes ``resolve_model`` return its
static default for ever, and a hand-kept model the provider has withdrawn stays
in the pickers. Both fail only at request time, so they are checked here.
"""

import ast
import json
from pathlib import Path

import pytest

from core.llm_models import LLM_PROVIDERS, _REGISTRY_PROVIDER
from core.model_registry import FALLBACK_PATH

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = json.loads(Path(FALLBACK_PATH).read_text(encoding="utf-8"))


def _literal_resolve_calls():
    """(file:line, provider, family) for each resolve_model() with literal names."""
    for folder in ("core", "gui", "cli", "providers", "scripts"):
        for path in sorted((ROOT / folder).rglob("*.py")):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8-sig"))):
                if not (isinstance(node, ast.Call)
                        and getattr(node.func, "id", None) == "resolve_model"):
                    continue
                names = [a.value for a in node.args[:2] if isinstance(a, ast.Constant)]
                if len(names) == 2:
                    yield f"{path.relative_to(ROOT).as_posix()}:{node.lineno}", *names


def test_every_resolved_family_exists_in_the_snapshot():
    calls = list(_literal_resolve_calls())
    assert calls, "the scan found no resolve_model() calls"
    missing = [
        (where, provider, family) for where, provider, family in calls
        if family not in SNAPSHOT["families"].get(_REGISTRY_PROVIDER.get(provider, provider), {})
    ]
    assert missing == []


@pytest.mark.parametrize("provider", ["openai", "anthropic", "gemini"])
def test_pickers_offer_no_withdrawn_models(provider):
    # all_ids keeps "carried_forward" models on purpose: they left the provider's
    # list, but the registry could still retrieve them (or could not check), so
    # they are not known to be retired. Retired ones are dropped from all_ids.
    listed = set(SNAPSHOT["all_ids"][provider])
    assert [m for m in LLM_PROVIDERS[provider].models if m not in listed] == []

"""Offline routing checks for the Images API. No provider credentials required."""

from base64 import b64encode
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from providers.openai import OpenAIProvider, rate_limiter


@pytest.fixture
def provider(monkeypatch):
    instance = OpenAIProvider({})
    client = Mock()
    client.images.generate.return_value = [
        SimpleNamespace(type="image_generation.completed", b64_json=b64encode(b"text-only")),
    ]
    monkeypatch.setattr(instance, "_ensure_client", lambda: client)
    monkeypatch.setattr(rate_limiter, "check_rate_limit", Mock())
    return instance, client.images


def stream(instance, callback, **kwargs):
    return instance.generate(
        "日本語 🌱", model="gpt-image-2", stream=True, partial_images=2,
        on_partial=callback, **kwargs,
    )


@pytest.mark.parametrize("references", [0, 1, 2])
def test_stream_uses_the_requested_images(provider, references, tmp_path):
    instance, images = provider
    path = tmp_path / "reference.png"
    path.write_bytes(b"second")
    kwargs = [{}, {"reference_image": b"first"}, {"reference_images": [b"first", path]}][references]
    endpoint = images.edit if references else images.generate
    prefix = "image_edit" if references else "image_generation"
    endpoint.return_value = [
        SimpleNamespace(type=f"{prefix}.partial_image", partial_image_index=1, b64_json=b64encode(b"preview")),
        SimpleNamespace(type=f"{prefix}.completed", b64_json=b64encode(b"final")),
    ]
    callback = Mock()

    assert stream(instance, callback, **kwargs) == ([], [b"final"])
    callback.assert_called_once_with(1, b"preview")
    endpoint.assert_called_once()
    params = endpoint.call_args.kwargs
    assert params["stream"] is True and params["partial_images"] == 2
    assert params["prompt"] == "日本語 🌱"
    if references:
        images.generate.assert_not_called()
        files = [params["image"]] if references == 1 else params["image"]
        assert [file.read() for file in files] == [b"first", b"second"][:references]
    else:
        images.edit.assert_not_called()
        assert "image" not in params


def test_interrupted_edit_does_not_submit_again(provider):
    instance, images = provider

    def interrupted():
        yield SimpleNamespace(type="image_edit.partial_image", b64_json=b64encode(b"preview"))
        raise RuntimeError("stream interrupted")

    images.edit.return_value = interrupted()
    with pytest.raises(RuntimeError, match="stream interrupted"):
        stream(instance, Mock(), reference_image=b"first")
    images.edit.assert_called_once()
    images.generate.assert_not_called()


def test_older_sdk_uses_one_sync_edit(provider):
    instance, images = provider
    received = []

    def edit(*, image, model, prompt, size, n, quality, output_format, moderation):
        received.append(image.read())
        return SimpleNamespace(data=[SimpleNamespace(b64_json=b64encode(b"edited"))])

    images.edit = edit
    assert stream(instance, Mock(), reference_image=b"ref") == ([], [b"edited"])
    assert received == [b"ref"]
    images.generate.assert_not_called()


def test_missing_reference_stops_before_submission(provider, tmp_path):
    instance, images = provider
    with pytest.raises(FileNotFoundError):
        stream(instance, Mock(), reference_image=tmp_path / "missing.png")
    images.edit.assert_not_called()
    images.generate.assert_not_called()


def test_empty_stream_does_not_start_a_second_generation(provider):
    instance, images = provider
    images.generate.return_value = iter(())
    with pytest.raises(RuntimeError, match="without a completed image"):
        stream(instance, Mock())
    images.generate.assert_called_once()


@pytest.mark.parametrize("fmt,options,expected", [
    ("webp", {"compression": 0}, 0),
    ("jpeg", {"compression": 45, "output_compression": 68}, 68),
    ("webp", {}, 100),
    ("png", {"output_compression": 50}, None),
    ("jpeg", {"output_compression": 101}, None),
])
def test_stream_edit_compression(provider, fmt, options, expected):
    instance, images = provider
    images.edit.return_value = [
        SimpleNamespace(type="image_edit.completed", b64_json=b64encode(b"edited")),
    ]
    stream(instance, Mock(), reference_image=b"ref", output_format=fmt, **options)
    params = images.edit.call_args.kwargs
    assert params["output_format"] == fmt
    assert params.get("output_compression") == expected


def test_uninspectable_edit_uses_sync_before_dispatch(provider, monkeypatch):
    instance, images = provider
    monkeypatch.setattr("inspect.signature", Mock(side_effect=ValueError("unknown signature")))
    images.edit.return_value = SimpleNamespace(data=[SimpleNamespace(b64_json=b64encode(b"edited"))])
    assert stream(instance, Mock(), reference_image=b"ref") == ([], [b"edited"])
    images.edit.assert_called_once()
    assert "stream" not in images.edit.call_args.kwargs


def test_rejected_stream_is_logged_without_repeating_edit(provider, caplog):
    instance, images = provider
    images.edit.side_effect = RuntimeError("rejected")
    with pytest.raises(RuntimeError, match="rejected"):
        stream(instance, Mock(), reference_image=b"ref")
    images.edit.assert_called_once()
    images.generate.assert_not_called()
    assert "Image streaming failed" in caplog.text

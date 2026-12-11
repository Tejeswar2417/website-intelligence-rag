import pytest

from backend.services.chunker import chunk_text


def test_chunk_text_returns_chunks():
    text = "Python is a programming language. " * 100

    chunks = chunk_text(text)

    assert len(chunks) > 1


def test_chunk_text_empty_input():
    assert chunk_text("") == []


def test_chunk_text_overlap():
    text = "A" * 1000

    chunks = chunk_text(
        text,
        chunk_size=200,
        overlap=50
    )

    assert chunks[0][-50:] == chunks[1][:50]


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_text("Python", chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_text("Python", chunk_size=100, overlap=100)
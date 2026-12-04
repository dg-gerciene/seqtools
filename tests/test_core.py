import pytest
from seqtools.core import gc_content, reverse_complement


def test_gc_content_half():
    assert gc_content("ATGC") == 0.5

def test_gc_content_all_gc():
    assert gc_content("GGCC") == 1.0


def test_gc_content_ignores_case():
    assert gc_content("atgc") == 0.5

def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content("")

def test_reverse_complement_upper():
    assert reverse_complement("ATGC") == "GCAT"

def test_reverse_complement_lower():
    assert reverse_complement("atgc") == "GCAT"

def test_reverse_complement_palindrome():
    assert reverse_complement("AAGCTT") == "AAGCTT"

def test_reverse_complement_unknown_base():
    assert reverse_complement("ATGN") == "NCAT"

def test_reverse_complement_empty_raises():
    with pytest.raises(ValueError):
        reverse_complement("")

def test_reverse_complement_invalid_characters_raises():
    with pytest.raises(ValueError):
        reverse_complement("ATBX")


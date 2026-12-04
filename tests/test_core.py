import pytest
from seqtools.core import gc_content


def test_gc_content_half():
    assert gc_content("ATGC") == 0.5

def test_gc_content_all_gc():
    assert gc_content("GGCC") == 1.0


def test_gc_content_ignores_case():
    assert gc_content("atgc") == 0.5


def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content("")
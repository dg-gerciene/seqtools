import pytest
from seqtools.core import gc_content, reverse_complement, translate


def test_gc_content_half():
    assert gc_content("ATGC") == 0.5

def test_gc_content_all_gc():
    assert gc_content("GGCC") == 1.0

def test_gc_content_ignores_case():
    assert gc_content("atgc") == 0.5

def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content("")

def test_reverse_complement_basic():
    assert reverse_complement("ATGC") == "GCAT"

def test_reverse_complement_ignores_case():
    assert reverse_complement("atgc") == "GCAT"

def test_reverse_complement_palindrome():
    assert reverse_complement("AAGCTT") == "AAGCTT"

def test_reverse_complement_with_n():
    assert reverse_complement("ATGN") == "NCAT"

def test_reverse_complement_empty_raises():
    with pytest.raises(ValueError):
        reverse_complement("")

def test_reverse_complement_invalid_bases_raises():
    with pytest.raises(ValueError):
        reverse_complement("ATBX")

def test_translate_basic():
    assert translate("ATGGCC") == "MA"

def test_translate_stop_codon():
    assert translate("ATGTAAGCC") == "M*"

def test_translate_leftover_bases():
    assert translate("ATGGC") == "M"

def test_translate_codon_with_n():
    assert translate("ANGGCC") == "XA"

def test_translate_ignores_case():
    assert translate("atggcc") == "MA"

def test_translate_invalid_bases_raises():
    with pytest.raises(ValueError, match="not valid"):
        translate("ATGXCC")

def test_translate_shorter_than_one_codon_raises():
    with pytest.raises(ValueError, match="at least one full codon"):
        translate("AT")

def test_translate_empty_raises():
    with pytest.raises(ValueError, match="empty"):
        translate("")

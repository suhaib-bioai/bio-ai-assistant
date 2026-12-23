from skills.dna_tools import gc_content, reverse_complement, translate_dna


def test_gc_content():
    assert gc_content("ATGCGC") == 66.67


def test_reverse_complement():
    assert reverse_complement("ATGCGC") == "GCGCAT"


def test_translate_dna():
    assert translate_dna("ATGTTCTAA") == "MF"
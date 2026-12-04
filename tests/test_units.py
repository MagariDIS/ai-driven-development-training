import pytest

from estimate.units import convert_length


def test_mm_to_cm():
    assert convert_length(25, "mm", "cm") == 2.5


def test_cm_to_mm():
    assert convert_length(3, "cm", "mm") == 30


def test_unknown_unit():
    with pytest.raises(ValueError):
        convert_length(1, "inch", "mm")

import pytest

from estimate.tax import with_tax


def test_with_tax_default_rate():
    assert with_tax(1000) == 1100


def test_with_tax_truncates_fraction():
    assert with_tax(1001) == 1101  # 1101.1円
    assert with_tax(1009) == 1109  # 1109.9円


def test_with_tax_custom_rate():
    assert with_tax(1001, rate=0.08) == 1081  # 1081.08円


def test_with_tax_avoids_float_error():
    # float の掛け算では 114.99999999999999 になり、114円にずれる
    assert with_tax(100, rate=0.15) == 115


def test_with_tax_zero_rate():
    assert with_tax(1001, rate=0) == 1001


def test_with_tax_negative_rate():
    with pytest.raises(ValueError):
        with_tax(1000, rate=-0.01)

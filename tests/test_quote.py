from estimate.quote import Item, total


def test_total_of_items():
    items = [Item("ボルト", 120, 10), Item("ナット", 45, 10)]
    assert total(items) == 1650


def test_total_rounds_half():
    items = [Item("板材", 101, 1.5)]  # 151.5円
    assert total(items) == 152


def test_total_empty():
    assert total([]) == 0


def test_total_rounds_half_up_on_even():
    items = [Item("板材", 101, 0.5)]  # 50.5円
    assert total(items) == 51

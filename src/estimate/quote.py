"""見積の明細と合計金額。"""

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal


@dataclass
class Item:
    """見積の明細1行。"""

    name: str
    unit_price: int  # 単価（円・税抜き）
    quantity: float  # 数量


def total(items: list[Item]) -> int:
    """見積の合計金額（円・税抜き）を返す。端数は四捨五入する。"""
    amount = sum(Decimal(item.unit_price) * Decimal(str(item.quantity)) for item in items)
    return int(Decimal(amount).quantize(Decimal("1"), rounding=ROUND_HALF_UP))

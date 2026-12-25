"""消費税の計算。"""

from decimal import ROUND_DOWN, Decimal


def with_tax(amount: int, rate: float = 0.10) -> int:
    """税抜き金額 amount（円）に消費税を足した金額（円）を返す。円未満は切り捨てる。

    rate が負の場合は ValueError を送出する。
    """
    if rate < 0:
        raise ValueError(f"税率は0以上にしてください: {rate}")
    taxed = Decimal(amount) * (1 + Decimal(str(rate)))
    return int(taxed.quantize(Decimal("1"), rounding=ROUND_DOWN))

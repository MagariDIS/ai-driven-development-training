"""長さの単位換算。"""

# 1単位あたりのミリメートル数
_MM_PER_UNIT = {
    "mm": 1.0,
    "cm": 10.0,
    "m": 100.0,
}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """長さを from_unit から to_unit へ換算する。

    対応する単位は mm / cm / m。
    """
    if from_unit not in _MM_PER_UNIT or to_unit not in _MM_PER_UNIT:
        raise ValueError(f"対応していない単位です: {from_unit} -> {to_unit}")
    millimeters = value * _MM_PER_UNIT[from_unit]
    return millimeters / _MM_PER_UNIT[to_unit]

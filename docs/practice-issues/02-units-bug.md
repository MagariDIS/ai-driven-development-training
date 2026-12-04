# メートルの換算が10倍ずれる不具合を直す

## 現象
`convert_length(1, "m", "mm")` が 1000 ではなく 100 を返す。

## 期待する動作
- `convert_length(1, "m", "mm")` は 1000
- `convert_length(2500, "mm", "m")` は 2.5
- 上の2つを確かめるテストを足す

## 触ってよいファイル範囲
- `src/estimate/units.py`
- `tests/test_units.py`

## 並列にしてよいか
- 01（消費税）とはファイルが重ならないので、並列にしてよい

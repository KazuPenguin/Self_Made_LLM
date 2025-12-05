"""
Phase 2.1: Tensorクラスの基本構造
実行コマンド: python src/tutorial_2_1.py

ゴール:
1. Tensorクラスの定義
2. データ(data)と勾配(grad)の保持
3. 計算グラフの構築（演算が行われたときに、どのTensorから生まれたかを記録する）
"""

class Tensor:
    def __init__(self, data, _children=(), _op=''):
        """
        data: 数値（今回はスカラー値 float を想定）
        _children: このTensorを作る元になったTensorたち (タプル)
        _op: このTensorを作った演算子 (例: '+', '*')
        """
        self.data = float(data)
        self.grad = 0.0 # 勾配（初期値は0）
        self._prev = set(_children) # 前のノード（集合として保持）
        self._op = _op # デバッグ用：どの演算で作られたか

    def __repr__(self):
        return f"Tensor(data={self.data:.4f}, grad={self.grad:.4f})"

    def __add__(self, other):
        """
        ゴール: 足し算の実装
        1. otherがTensorでなければTensor化する
        2. self.data と other.data を足す
        3. 新しいTensorを作って返す
           - その際、_children に (self, other) を渡す
           - _op に '+' を渡す
        """
        other = other if isinstance(other, Tensor) else Tensor(other)
        # TODO: ここを実装してください
        # out = Tensor(..., _children=..., _op='+')
        return Tensor(0.0) # ダミー

    def __mul__(self, other):
        """
        ゴール: 掛け算の実装
        1. otherがTensorでなければTensor化する
        2. self.data と other.data を掛ける
        3. 新しいTensorを作って返す
           - _children に (self, other) を渡す
           - _op に '*' を渡す
        """
        other = other if isinstance(other, Tensor) else Tensor(other)
        # TODO: ここを実装してください
        return Tensor(0.0) # ダミー

def test():
    print("--- 演習1: Tensorの作成と演算 ---")
    x = Tensor(2.0)
    y = Tensor(3.0)
    
    print(f"x: {x}")
    print(f"y: {y}")

    # 足し算
    z = x + y
    print(f"z = x + y: {z}")
    
    if z.data == 5.0 and x in z._prev and y in z._prev and z._op == '+':
        print("✅ Add OK")
    else:
        print(f"❌ Add NG: data={z.data}, _prev={z._prev}, _op={z._op}")

    # 掛け算
    w = x * y
    print(f"w = x * y: {w}")
    
    if w.data == 6.0 and x in w._prev and y in w._prev and w._op == '*':
        print("✅ Mul OK")
    else:
        print(f"❌ Mul NG: data={w.data}, _prev={w._prev}, _op={w._op}")

    # 複合演算
    # q = (x + y) * z
    #   = (2 + 3) * 5 = 25
    q = z * z
    print(f"q = z * z: {q}")
    
    if q.data == 25.0 and z in q._prev:
        print("✅ Complex OK")
    else:
        print(f"❌ Complex NG: {q}")

if __name__ == "__main__":
    test()

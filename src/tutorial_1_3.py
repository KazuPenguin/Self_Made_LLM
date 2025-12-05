"""
Phase 1.3: 微積分と勾配
実行コマンド: python src/tutorial_1_3.py

ゴール:
1. 数値微分 (Numerical Differentiation) の実装
2. 連鎖律 (Chain Rule) を使った手計算での勾配確認
"""

import math

def numerical_diff(f, x, h=1e-4):
    """
    ゴール: 中心差分近似を使って関数 f の x における微分係数を計算する。
    式: (f(x + h) - f(x - h)) / (2 * h)
    """
    # TODO: ここを実装してください
    return (f(x + h) - f(x - h)) / (2 * h)

def exercise_chain_rule(x, y, z):
    """
    ゴール: 計算グラフ L = (x + y) * z を考え、
    連鎖律を使って dL/dx, dL/dy, dL/dz を手計算で求める。
    
    順伝播 (Forward):
    q = x + y
    L = q * z
    
    逆伝播 (Backward):
    dL/dL = 1
    dL/dz = q
    dL/dq = z
    dL/dx = dL/dq * dq/dx
    dL/dy = dL/dq * dq/dy
    
    戻り値: (dL/dx, dL/dy, dL/dz) のタプル
    """
    # 順伝播 (計算の確認用)
    q = x + y
    L = q * z
    
    # 逆伝播 (ここを実装)
    # TODO: 以下の変数を正しい値に書き換えてください
    dL_dz = q
    dL_dq = z
    
    dq_dx = 1.0 # q = x + y なので x で微分すると 1
    dq_dy = 1.0 # q = x + y なので y で微分すると 1
    
    dL_dx = z # 連鎖律: dL/dq * dq/dx
    dL_dy = z # 連鎖律: dL/dq * dq/dy
    
    return dL_dx, dL_dy, dL_dz

def test():
    print("--- 演習1: 数値微分 ---")
    def func(x):
        return x**2
    
    x = 3.0
    grad = numerical_diff(func, x)
    expected = 6.0 # f'(x) = 2x -> 2*3 = 6
    
    print(f"f(x) = x^2, x={x}")
    print(f"数値微分の結果: {grad:.5f}")
    print(f"期待される結果:  {expected:.5f}")
    
    if abs(grad - expected) < 1e-3:
        print("✅ OK")
    else:
        print("❌ NG")

    print("\n--- 演習2: 連鎖律 (手計算でのバックプロパゲーション) ---")
    x, y, z = -2.0, 5.0, -4.0
    
    # 順伝播: q = -2 + 5 = 3, L = 3 * -4 = -12
    # 逆伝播:
    # dL/dz = q = 3
    # dL/dq = z = -4
    # dL/dx = -4 * 1 = -4
    # dL/dy = -4 * 1 = -4
    
    dx, dy, dz = exercise_chain_rule(x, y, z)
    print(f"入力: x={x}, y={y}, z={z}")
    print(f"勾配: dx={dx}, dy={dy}, dz={dz}")
    
    expected_dx, expected_dy, expected_dz = -4.0, -4.0, 3.0
    
    if (dx, dy, dz) == (expected_dx, expected_dy, expected_dz):
        print("✅ OK")
    else:
        print(f"❌ NG: 期待値 {(expected_dx, expected_dy, expected_dz)}")

    # 数値微分での確認（検算）
    print("\n--- 数値微分による検証 ---")
    h = 1e-4
    # dL/dx のチェック
    L_plus = ((x + h) + y) * z
    L_minus = ((x - h) + y) * z
    num_dx = (L_plus - L_minus) / (2 * h)
    print(f"数値微分 dx: {num_dx:.5f} (手計算: {dx})")
    
    if abs(num_dx - dx) < 1e-3:
         print("✅ 整合性チェック OK")
    else:
         print("❌ 整合性チェック NG")

if __name__ == "__main__":
    test()

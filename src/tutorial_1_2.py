"""
Phase 1.2: ゼロからの線形代数
実行コマンド: python src/tutorial_1_2.py

ゴール:
1. Matrixクラスの実装
2. 行列の基本操作（転置、加算）
3. 行列積 (Matrix Multiplication) の実装
"""

import random

class Matrix:
    def __init__(self, data):
        """
        data: リストのリスト (例: [[1, 2], [3, 4]])
        """
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __repr__(self):
        return f"Matrix({self.data})"

    def zeros(rows, cols):
        """
        ゴール: 指定されたサイズのゼロ行列を作成するクラスメソッド
        例: Matrix.zeros(2, 3) -> Matrix([[0, 0, 0], [0, 0, 0]])
        """
        # TODO: ここを実装してください
        return Matrix([[0 for j in range(cols)] for i in range(rows)])

    def transpose(self):
        """
        ゴール: 転置行列を返す
        行と列を入れ替える。
        例: [[1, 2], [3, 4]] -> [[1, 3], [2, 4]]
        """
        # TODO: ここを実装してください
        return Matrix([[self.data[j][i] for j in range(self.rows)] for i in range(self.cols)])

    def __add__(self, other):
        """
        ゴール: 行列の加算
        要素ごとの足し算。サイズが合わない場合はエラーを出しても良いが、今回は合う前提でOK。
        """
        # TODO: ここを実装してください
        return Matrix([[self.data[i][j] + other.data[i][j] for j in range(self.cols)]for i in range(self.rows)])

    def matmul(self, other):
        """
        ゴール: 行列積 (Matrix Multiplication)
        self (A) と other (B) の掛け算。
        Aのサイズ: (m, n), Bのサイズ: (n, p) -> 結果のサイズ: (m, p)
        
        ヒント: 3重ループを使います。
        C[i][j] = sum(A[i][k] * B[k][j] for k in range(n))
        """
        if self.cols != other.rows:
            raise ValueError(f"Shape mismatch: {self.cols} != {other.rows}")
        
        # TODO: ここを実装してください
        return Matrix([[sum([self.data[q][i]*other.data[i][j] for i in range(self.cols)]) for j in range(other.cols)]for q in range(self.rows)])

def test():
    print("--- Exercise 1: Zeros ---")
    z = Matrix.zeros(2, 3)
    print(f"Zeros(2, 3): {z}")
    if z.data == [[0, 0, 0], [0, 0, 0]]:
        print("✅ OK")
    else:
        print("❌ NG")

    print("\n--- Exercise 2: Transpose ---")
    m = Matrix([[1, 2, 3], [4, 5, 6]])
    t = m.transpose()
    print(f"Original: {m}")
    print(f"Transposed: {t}")
    if t.data == [[1, 4], [2, 5], [3, 6]]:
        print("✅ OK")
    else:
        print("❌ NG")

    print("\n--- Exercise 3: Add ---")
    m1 = Matrix([[1, 2], [3, 4]])
    m2 = Matrix([[5, 6], [7, 8]])
    add_res = m1 + m2
    print(f"Add result: {add_res}")
    if add_res.data == [[6, 8], [10, 12]]:
        print("✅ OK")
    else:
        print("❌ NG")

    print("\n--- Exercise 4: MatMul ---")
    # (2, 3) x (3, 2) -> (2, 2)
    A = Matrix([[1, 2, 3], [4, 5, 6]])
    B = Matrix([[7, 8], [9, 1], [2, 3]])
    C = A.matmul(B)
    
    # 計算確認:
    # [1*7 + 2*9 + 3*2, 1*8 + 2*1 + 3*3] = [7+18+6, 8+2+9] = [31, 19]
    # [4*7 + 5*9 + 6*2, 4*8 + 5*1 + 6*3] = [28+45+12, 32+5+18] = [85, 55]
    expected = [[31, 19], [85, 55]]
    
    print(f"MatMul result: {C}")
    if C.data == expected:
        print("✅ OK")
    else:
        print(f"❌ NG: Expected {expected}, but got {C.data}")

if __name__ == "__main__":
    test()

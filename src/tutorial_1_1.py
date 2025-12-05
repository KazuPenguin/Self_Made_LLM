"""
Phase 1.1: Pythonの基礎復習
このファイルのテストが通るように、コードを完成させてください。
実行コマンド: python src/tutorial_1_1.py
"""

def exercise_1_list_comprehension():
    """
    ゴール: リスト内包表記を使って、0から9までの偶数の2乗のリストを作成する。
    期待される結果: [0, 4, 16, 36, 64]
    """
    # TODO: ここを実装してください
    result = [x**2 for x in range(10) if x % 2 == 0] 
    return result

class Vector:
    """
    ゴール: ベクトルを表すクラスを作成し、基本的な演算を実装する。
    """
    def __init__(self, elements):
        """
        リストを受け取って保存する。
        例: v = Vector([1, 2, 3])
        """
        self.elements = elements

    def __repr__(self):
        """
        ゴール: print(v) したときに分かりやすい文字列を返す。
        例: "Vector([1, 2, 3])"
        """
        return f"Vector({self.elements})"

    def __add__(self, other):
        """
        ゴール: + 演算子を実装する。
        要素ごとの足し算を行い、新しいVectorを返す。
        例: Vector([1, 2]) + Vector([3, 4]) == Vector([4, 6])
        """
        # ヒント: len(self.elements) == len(other.elements) を確認すると良いでしょう
        # TODO: ここを実装してください

        return Vector([x + y for x,y in zip(self.elements,other.elements)])

    def __mul__(self, scalar):
        """
        ゴール: * 演算子を実装する（スカラー倍）。
        全ての要素を scalar 倍した新しいVectorを返す。
        例: Vector([1, 2]) * 3 == Vector([3, 6])
        """
        # TODO: ここを実装してください
        return Vector([i * scalar for i in self.elements])

def test():
    print("--- Exercise 1: List Comprehension ---")
    res1 = exercise_1_list_comprehension()
    expected1 = [0, 4, 16, 36, 64]
    if res1 == expected1:
        print("✅ OK")
    else:
        print(f"❌ NG: Expected {expected1}, but got {res1}")

    print("\n--- Exercise 2: Vector Class ---")
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])
    
    # __repr__ check
    print(f"v1: {v1}") 

    # __add__ check
    v3 = v1 + v2
    expected_v3 = [5, 7, 9]
    if v3.elements == expected_v3:
        print("✅ Add OK")
    else:
        print(f"❌ Add NG: Expected {expected_v3}, but got {v3.elements}")

    # __mul__ check
    v4 = v1 * 2
    expected_v4 = [2, 4, 6]
    if v4.elements == expected_v4:
        print("✅ Mul OK")
    else:
        print(f"❌ Mul NG: Expected {expected_v4}, but got {v4.elements}")

if __name__ == "__main__":
    test()

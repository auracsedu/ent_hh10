import ast
import inspect
import random

import problem_01
from problem_01 import bubble_comparisons, insertion_comparisons, selection_comparisons


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_01))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


def test_버블_예시():
    a = [5, 3, 8, 1, 2]
    assert bubble_comparisons(a) == 10
    assert a == [1, 2, 3, 5, 8], "arr가 제자리에서 정렬되어야 합니다"
    assert bubble_comparisons([1, 2, 3, 4, 5]) == 4, "정렬된 입력은 첫 회전(비교 n-1번)만 하고 멈춥니다"


def test_선택_예시():
    a = [5, 3, 8, 1, 2]
    assert selection_comparisons(a) == 10
    assert a == [1, 2, 3, 5, 8]
    assert selection_comparisons([1, 2, 3, 4, 5]) == 10, "선택 정렬은 정렬되어 있어도 끝까지 비교합니다"


def test_삽입_예시():
    a = [5, 3, 8, 1, 2]
    assert insertion_comparisons(a) == 9
    assert a == [1, 2, 3, 5, 8]
    assert insertion_comparisons([1, 2, 3, 4, 5]) == 4


def test_빈_리스트와_한_개():
    for f in (bubble_comparisons, selection_comparisons, insertion_comparisons):
        assert f([]) == 0
        assert f([7]) == 0


def test_거꾸로_된_입력은_셋_다_최악():
    for n in (2, 5, 10, 30):
        worst = n * (n - 1) // 2
        assert bubble_comparisons(list(range(n, 0, -1))) == worst
        assert selection_comparisons(list(range(n, 0, -1))) == worst
        assert insertion_comparisons(list(range(n, 0, -1))) == worst


def test_정렬된_입력():
    for n in (2, 10, 50):
        assert bubble_comparisons(list(range(n))) == n - 1
        assert selection_comparisons(list(range(n))) == n * (n - 1) // 2
        assert insertion_comparisons(list(range(n))) == n - 1


def _bubble_ref(a):
    n = len(a); c = 0
    for k in range(n - 1):
        s = False
        for j in range(n - 1 - k):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]; s = True
        if not s:
            break
    return c


def _inversions(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])


def _insertion_ref(a):
    # 비교 횟수 = 민 횟수 + (맨 앞까지 가지 않고 멈춘 회전 수)
    c = 0
    for i in range(1, len(a)):
        x = a[i]; j = i - 1
        while j >= 0:
            c += 1
            if a[j] > x:
                a[j + 1] = a[j]; j -= 1
            else:
                break
        a[j + 1] = x
    return c


def test_무작위():
    rng = random.Random(100)
    for _ in range(100):
        arr = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
        n = len(arr)
        b = arr[:]; assert bubble_comparisons(b) == _bubble_ref(arr[:]), f"버블, arr = {arr}"
        assert b == sorted(arr)
        s = arr[:]; assert selection_comparisons(s) == max(0, n * (n - 1) // 2), f"선택, arr = {arr}"
        assert s == sorted(arr)
        i = arr[:]; got = insertion_comparisons(i)
        assert got == _insertion_ref(arr[:]), f"삽입, arr = {arr}"
        assert _inversions(arr) <= got, "삽입 정렬의 비교 횟수는 민 횟수(역순 쌍 수)보다 적을 수 없습니다"
        assert i == sorted(arr)

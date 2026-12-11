import ast
import inspect
import random

import pytest

import problem_05
from problem_05 import quick_sort_fast


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_05))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 정렬하세요"


def test_예시():
    arr = [5, 3, 8, 1, 2]
    assert quick_sort_fast(arr) is None
    assert arr == [1, 2, 3, 5, 8]


def test_작은_입력():
    for arr in ([], [1], [2, 1], [1, 2], [3, 3, 3]):
        expected = sorted(arr)
        quick_sort_fast(arr)
        assert arr == expected


def test_무작위():
    rng = random.Random(500)
    for _ in range(100):
        arr = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        expected = sorted(arr)
        quick_sort_fast(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"


@pytest.mark.timeout(10)
def test_정렬된_10만_개():
    arr = list(range(100_000))
    quick_sort_fast(arr)
    assert arr == list(range(100_000))


@pytest.mark.timeout(10)
def test_거꾸로_된_10만_개():
    arr = list(range(100_000, 0, -1))
    quick_sort_fast(arr)
    assert arr == list(range(1, 100_001))


@pytest.mark.timeout(10)
def test_섞인_10만_개():
    rng = random.Random(501)
    arr = [rng.randint(0, 10**9) for _ in range(100_000)]
    expected = sorted(arr)
    quick_sort_fast(arr)
    assert arr == expected


@pytest.mark.timeout(10)
def test_모두_같은_10만_개():
    arr = [7] * 100_000
    quick_sort_fast(arr)
    assert arr == [7] * 100_000


@pytest.mark.timeout(10)
def test_값이_세_종류뿐인_10만_개():
    rng = random.Random(502)
    arr = [rng.randint(0, 2) for _ in range(100_000)]
    expected = sorted(arr)
    quick_sort_fast(arr)
    assert arr == expected


def test_같은_값이_많은_작은_입력():
    rng = random.Random(503)
    for _ in range(100):
        arr = [rng.randint(0, 3) for _ in range(rng.randint(0, 40))]
        expected = sorted(arr)
        quick_sort_fast(arr)
        assert arr == expected, f"정렬 결과가 틀렸습니다: {arr}"

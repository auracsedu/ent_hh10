import ast
import inspect
import random

import pytest

import problem_02
from problem_02 import merge_k


def test_sorted나_sort나_heapq를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_02))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 합치세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 합치세요"
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in node.names] + [getattr(node, "module", None) or ""]
            assert not any("heapq" in n for n in names), "heapq는 쓰지 않습니다"


def test_예시():
    assert merge_k([[1, 4, 9], [2, 3], [5]]) == [1, 2, 3, 4, 5, 9]
    assert merge_k([[], [7], []]) == [7]
    assert merge_k([]) == []


def test_한_개와_빈_것들():
    assert merge_k([[1, 2, 3]]) == [1, 2, 3]
    assert merge_k([[], []]) == []


def test_같은_값():
    assert merge_k([[1, 1, 2], [1, 2], [2, 2]]) == [1, 1, 1, 2, 2, 2, 2]


def test_입력을_바꾸지_않는다():
    lists = [[1, 3], [2]]
    out = merge_k(lists)
    assert lists == [[1, 3], [2]], "lists나 안쪽 리스트가 바뀌었습니다"
    single = [[4, 5]]
    out = merge_k(single)
    out.append(99)
    assert single == [[4, 5]], "리스트가 하나일 때도 새 리스트를 돌려줘야 합니다"


def test_무작위():
    rng = random.Random(200)
    for _ in range(100):
        lists = [sorted(rng.randint(0, 50) for _ in range(rng.randint(0, 6))) for _ in range(rng.randint(0, 8))]
        expected = sorted(x for l in lists for x in l)
        assert merge_k(lists) == expected, f"lists = {lists}"


@pytest.mark.timeout(5)
def test_반_2000개도_빠르다():
    rng = random.Random(201)
    lists = [sorted(rng.randint(1000, 2000) for _ in range(50)) for _ in range(2000)]
    expected = sorted(x for l in lists for x in l)
    assert merge_k(lists) == expected

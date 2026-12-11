import ast
import inspect
import random

import pytest

import problem_03
from problem_03 import counting_sort_scores


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_03))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 세어서 정렬하세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 세어서 정렬하세요"


RECORDS = [("가온", 90), ("나래", 70), ("다온", 90), ("라희", 0), ("마루", 70)]


def test_예시():
    assert counting_sort_scores(RECORDS) == [("라희", 0), ("나래", 70), ("마루", 70), ("가온", 90), ("다온", 90)]


def test_입력을_바꾸지_않는다():
    records = list(RECORDS)
    counting_sort_scores(records)
    assert records == RECORDS, "records가 바뀌었습니다"


def test_빈_리스트와_양_끝_점수():
    assert counting_sort_scores([]) == []
    assert counting_sort_scores([("가", 100), ("나", 0)]) == [("나", 0), ("가", 100)]


def test_안정_정렬():
    rng = random.Random(300)
    for _ in range(50):
        records = [(f"학생{i}", rng.randint(0, 100)) for i in range(rng.randint(0, 60))]
        expected = sorted(records, key=lambda r: r[1])
        assert counting_sort_scores(records) == expected, "점수가 같으면 원래 순서를 지켜야 합니다"


@pytest.mark.timeout(5)
def test_20만_명도_빠르다():
    rng = random.Random(301)
    records = [(i, rng.randint(0, 100)) for i in range(200_000)]
    assert counting_sort_scores(records) == sorted(records, key=lambda r: r[1])

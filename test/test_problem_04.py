import random

import pytest

from problem_04 import count_inversions


def brute(arr):
    return sum(1 for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j])


def test_예시():
    assert count_inversions([5, 3, 8, 1, 2]) == 7
    assert count_inversions([1, 2, 3]) == 0
    assert count_inversions([3, 2, 1]) == 3
    assert count_inversions([]) == 0
    assert count_inversions([4]) == 0


def test_같은_값은_역순_쌍이_아니다():
    assert count_inversions([2, 2, 1]) == 2
    assert count_inversions([1, 1, 1, 1]) == 0
    assert count_inversions([2, 1, 2, 1]) == 3


def test_입력을_바꾸지_않는다():
    arr = [3, 1, 2]
    count_inversions(arr)
    assert arr == [3, 1, 2], "count_inversions가 arr를 바꿨습니다"


def test_무작위_작은_입력():
    rng = random.Random(70)
    for _ in range(100):
        arr = [rng.randint(-10, 10) for _ in range(rng.randint(0, 30))]
        assert count_inversions(arr) == brute(arr), f"arr = {arr}"


@pytest.mark.timeout(5)
def test_원소_10만_개도_빠르다():
    n = 100_000
    arr = list(range(n, 0, -1))
    assert count_inversions(arr) == n * (n - 1) // 2, "거꾸로 된 n개는 n(n-1)/2 쌍입니다"
    rng = random.Random(71)
    arr = [rng.randint(0, 1000) for _ in range(n)]
    result = count_inversions(arr)
    # 개수가 맞는지는 위에서 확인했으니 여기서는 형식과 시간만 봅니다
    assert isinstance(result, int) and 0 <= result <= n * (n - 1) // 2

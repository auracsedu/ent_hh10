"""
문제 1. 비교 횟수 세기 (세 가지 O(n^2) 정렬은 정말 똑같이 느릴까?)

수업에서 만든 버블·선택·삽입 정렬은 모두 최악 O(n^2) 입니다. 그런데 입력이
"이미 정렬됨", "거꾸로", "거의 정렬됨"일 때도 똑같이 느릴까요? 원소끼리 비교한
횟수를 직접 세어 확인합니다.

세 함수 모두 arr를 제자리에서 오름차순으로 정렬하고, "원소끼리 크기를 비교한
횟수"를 돌려줍니다. 원소끼리의 비교란 arr[a] > arr[b] 처럼 리스트의 두 값을
견주는 것입니다. j >= 0 처럼 위치를 검사하는 것은 세지 않습니다.

(1) bubble_comparisons(arr)
    수업 문제 1과 같은 버블 정렬입니다.
        - k번째 회전(k = 0, 1, ...)은 j = 0 .. n-2-k 에서 arr[j] > arr[j+1] 을 비교
        - 한 회전 동안 교환이 없으면 멈춤, 회전은 많아야 n - 1번

(2) selection_comparisons(arr)
    수업 문제 2와 같은 선택 정렬입니다.
        - i = 0 .. n-2 회전, 회전마다 j = i+1 .. n-1 에서 arr[j] < arr[min_idx] 를 비교

(3) insertion_comparisons(arr)
    수업 문제 3과 같은 삽입 정렬입니다.
        - i = 1 .. n-1 마다 x = arr[i], j = i - 1 에서 시작해
          "j >= 0 이면 arr[j] > x 를 비교하고, 참이면 밀고 j를 1 줄임"을 반복
        - j가 -1이 되어 멈추면 그때는 비교하지 않습니다.

예시
    a = [5, 3, 8, 1, 2]
    bubble_comparisons(a)       -> 10    # 4 + 3 + 2 + 1
    a                           -> [1, 2, 3, 5, 8]

    selection_comparisons([5, 3, 8, 1, 2])      -> 10   # 항상 n(n-1)/2
    insertion_comparisons([5, 3, 8, 1, 2])      -> 9

    bubble_comparisons([1, 2, 3, 4, 5])         -> 4    # 첫 회전에 교환 없음
    selection_comparisons([1, 2, 3, 4, 5])      -> 10   # 정렬되어 있어도 끝까지 봄
    insertion_comparisons([1, 2, 3, 4, 5])      -> 4    # 회전마다 한 번

생각해 볼 거리 (테스트하지 않습니다)
    n = 1000 으로 세 가지 입력(정렬됨, 거꾸로, 무작위)을 만들어 표를 채워 보세요.
    "거의 정렬된" 입력(정렬된 리스트에서 몇 쌍만 바꾼 것)에서는 어느 정렬이
    가장 유리한가요? 교재 6.1 표의 "최선 O(n)" 이 무슨 뜻인지 숫자로 보입니다.

힌트
    - 비교하는 줄 바로 앞(또는 바로 뒤)에서 count += 1 을 합니다.
    - 삽입 정렬은 while 조건 안에서 비교가 일어납니다. while 을
      while j >= 0: 로 바꾸고, 안에서 비교·count·break 를 직접 쓰면 세기 쉽습니다.
    - sorted() 나 .sort() 는 쓰지 않습니다.
"""


def bubble_comparisons(arr: list) -> int:
    raise NotImplementedError


def selection_comparisons(arr: list) -> int:
    raise NotImplementedError


def insertion_comparisons(arr: list) -> int:
    raise NotImplementedError

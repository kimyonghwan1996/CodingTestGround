n = int(input())
a = list(map(int, input().split()))

ans = []
limit = n  # 탐색할 범위의 오른쪽 끝 (0-based 인덱스 기준 limit - 1까지 확인)

while limit > 0:
    max_val = -1
    max_idx = -1

    # 왼쪽(0)부터 오른쪽(limit - 1)으로 순회하며
    # 엄격한 부등호(>)를 사용해 동점일 때 가장 왼쪽 인덱스를 유지
    for i in range(limit):
        if a[i] > max_val:
            max_val = a[i]
            max_idx = i

    # 위치는 1 이상 n 이하로 출력
    ans.append(str(max_idx + 1))

    # 방금 뽑은 원소의 왼쪽 구간만 다음 탐색 대상으로 설정
    limit = max_idx

print(" ".join(ans))
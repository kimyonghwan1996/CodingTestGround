n, q = map(int, input().split())
arr = list(map(int, input().split()))

for _ in range(q):
    query = list(map(int, input().split()))

    if query[0] == 1:
        a = query[1]
        print(arr[a - 1])

    elif query[0] == 2:
        b = query[1]

        if b in arr:
            print(arr.index(b) + 1)
        else:
            print(0)

    else:  # query[0] == 3
        s, e = query[1], query[2]
        print(*arr[s - 1:e])
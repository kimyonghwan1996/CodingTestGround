lst = list(map(int, input().split()))

for i in lst:
    if i == 0:
        break
    elif i % 2 == 0:
        print(i//2, end=" ")
    elif i % 2 != 0:
        print(i+3, end=" ")
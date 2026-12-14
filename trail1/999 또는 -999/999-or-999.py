lst = list(map(int, input().split()))
min_a = float("inf")
max_a = float("-inf")
for i in lst:
    if i == 999 or i == -999:
        break
    min_a, max_a = min(min_a, i), max(max_a, i)
print(max_a, min_a)
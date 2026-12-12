n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

found = False
for i in range(n - m + 1):
    if a[i : i + m] == b:
        found = True
        break

print("Yes" if found else "No")
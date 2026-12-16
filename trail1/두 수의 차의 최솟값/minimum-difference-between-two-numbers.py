n = int(input())
price = list(map(int, input().split()))
min_n = float("inf")
for i in range(n):
    if i == n-1:
        break
    min_n = min(min_n, abs(price[i]-price[i+1]))
print(min_n)
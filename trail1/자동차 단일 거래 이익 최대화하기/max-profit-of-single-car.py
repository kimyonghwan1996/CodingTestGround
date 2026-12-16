n = int(input())
price = list(map(int, input().split()))
max_num = 0
for i in range(n):
    # print(price[i+1:])
    if i == n-1:
        break
    max_num = max(max_num, max(price[i+1:]) - price[i])
# Please write your code here.
print(max_num)

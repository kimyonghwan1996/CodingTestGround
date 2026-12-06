a, b = map(int, input().split())
c, d = float('inf'), float('inf')
cnt = dict()

while True:
    c, d = a // b, a % b
    a = c
    if d not in cnt:
        cnt[d] = 1
    else:
        cnt[d] += 1
    # print(cnt)
    if c <= 1:
        break

sum_num = 0
for x in cnt.values():
  # print(x, y)
  sum_num += x**2
print(sum_num)
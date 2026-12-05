from collections import Counter

lst = list(map(int, input().split()))
tens = []

for x in lst:
  if x == 0:
    break
  tens.append(x // 10)

counts = Counter(tens)

for i in range(1, 10):
  print(f"{i} - {counts[i]}")
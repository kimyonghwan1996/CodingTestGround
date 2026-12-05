from collections import Counter

lst = list(map(int, input().split()))
counts = Counter(lst)

for i in range(1,7):
  print(f"{i} - {counts[i]}")
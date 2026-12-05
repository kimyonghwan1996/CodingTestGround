from collections import Counter

lst = list(map(int, input().split()))
bands = []

for x in lst:
  if x == 0:
    break
  if x >= 10:
    bands.append((x // 10) * 10)

counts = Counter(bands)

for score in range(100, 0, -10):
  print(f"{score} - {counts[score]}")
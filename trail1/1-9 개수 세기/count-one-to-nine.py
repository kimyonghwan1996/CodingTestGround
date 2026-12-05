from collections import Counter

n = int(input())
lst = list(map(int, input().split()))
counts = Counter(lst)

for i in range(1, 10):
  print(counts[i])
n = int(input())
nums = list(map(int, input().split()))

unique_nums = [x for x in nums if nums.count(x) == 1]

if unique_nums:
  print(max(unique_nums))
else:
  print(-1)
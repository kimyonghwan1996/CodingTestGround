lst = list(map(int, input().split()))
under_500 = [i for i in lst if i < 500]
over_500 = [i for i in lst if i > 500]

print(max(under_500), min(over_500))
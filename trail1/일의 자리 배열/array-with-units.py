# lst = list(map(int, input().split()))
# print(lst)
a, b = input().split()
print(a, b, end=" ")
for _ in range(3,11):
    a, b = int(b), int(b)+int(a)
    if b >= 10:
        b = b%10
    print(b, end=" ")
a, b = map(int, input().split())
print(a, b, end=" ")
for _ in range(3, 11):
    a, b = b, 2*a + b
    print(b, end=" ")
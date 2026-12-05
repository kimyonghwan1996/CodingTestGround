n = int(input())
lst = [1, n]
a = 1
print(a, n, end= " ")
for _ in range(3, 100):
    a, n = n, a + n
    print(n, end=" ")
    if n > 100:
        break
# print(lst)
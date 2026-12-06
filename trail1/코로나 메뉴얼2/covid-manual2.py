from collections import Counter

lst = [list(input().split()) for _ in range(3)]
# print(lst)
lst2 = []
for a, b in lst:
  if a == "Y" and int(b) >= 37:
    lst2.append("A")
  elif a == "N" and int(b) >= 37:
    lst2.append("B")
  elif a == "Y" and int(b) < 37:
    lst2.append("C")
  else:
    lst2.append("D")

cnts = Counter(lst2)
A_tf = False

for i in ("A", "B", "C", "D"):
  if i == "A" and cnts[i] >=2:
    A_tf = True
  print(cnts[i], end= " ")
if A_tf:
  print("E")
def safetyA(x):
  if x == 1:
    return 1
  return safetyBC(x-1)
def safetyBC(x):
  if x == 1:
    return 2
  return 2*(safetyA(x-1)+safetyBC(x-1))
a = int(input())
print(safetyA(a)+safetyBC(a))
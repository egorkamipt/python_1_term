s = input()
N = int(input())
a = []
for i in range(len(s)-N+1):
  if s.count(s[i:i+N]) > 1:
    a.append(s[i:i+N])
print(sorted(set(a)))
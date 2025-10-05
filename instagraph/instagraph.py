N, M = map(int, input().split())
G = {}
for i in range(N + 1):
    G[i] = set()
for _ in range(M):
    u, v = map(int, input().split())
    G[v].add(u)


fol = [0] * (N + 1)

for i in range(1, N + 1):
    for el in G[i]:
        if(i in G[el]):
            continue
        fol[i] += 1

max = (-1,-1)
for i in range(1, N + 1):
    if fol[i] > max[1]:
        max = (i, fol[i])

print(f"{max[0]} {max[1]}")

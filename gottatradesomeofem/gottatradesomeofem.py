n, m, k = map(int, input().split())

G = {}

for i in range(1, n+1):
    G[i] = []

for _ in range(m):
    a, b = map(int, input().split())
    G[a].append(b) 
    G[b].append(a) 

print(G)

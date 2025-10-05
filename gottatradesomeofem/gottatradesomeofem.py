def addAll(a, b):
    for el in b:
        a.add(el)
    return a
class UF:
    def __init__(self, n):
        self.Id = [i for i in range(n + 1)] # only use A[1], ..., A[n]
        self.size = [1 for _ in range( n + 1)] # only use A[1], ..., A[n]
        self.friends = [set() for _ in range(n+1)]

    def find(self, p):
        while(p != self.Id[p]):
            p = self.Id[p]
        return p
    def union(self, p, q):
        i = self.find(p)
        j = self.find(q)
        if (i == j):
            return
        if self.size[i] < self.size[j]:
            self.Id[i] = j;
            self.size[j] += self.size[i]
            self.friends[j] = addAll(self.friends[j], self.friends[i])
        else:
            self.Id[j] = i;
            self.size[i] += self.size[j]
            self.friends[i] = addAll(self.friends[i], self.friends[j])

n, m, k = map(int, input().split())

uf = UF(n)

for _ in range(m):
    a,b = map(int, input().split())
    uf.union(a, b)

color = [0] * (n + 1)
visited = set()
for i in range(n + 1):
    j = uf.find(i)
    if j in visited:
        continue
    visited.add(j)
    game = 1
    color[i] = game 
    game += 1
    for el in uf.friends[j]:
        visited.add(el)
        color[el] = game
        game += 1
        game = game % (k+1)
    if uf.size[j] < k:
        print("impossible")
        exit()

print(" ".join(color))




import math
def dist(a, b):
    x = a[0]-b[0]
    y = a[1] - b[1]
    return math.sqrt(x**2 +y**2)

N = int(input())

lst = []

for _ in range(N):
    x ,y = map(int, input().split())
    lst.append((x,y))

point = lst[0]
max = (-1, -1)
for i in range(1, N):
    dst = dist(point, lst[i])
    if dst > max[1]:
        max = (i, dst)

point = max[0]

lst2 = []
for i in range(N):
    if i == point:
        continue
    lst2.append((i, dist(lst[point], lst[i])))

lst2.sort(key=lambda p : p[1])

sum = 0
point1 = lst2[0][0]
sum += dist(lst[point], lst[point1])

for i in range(1, N-1):
    point1 = lst[lst2[i-1][0]]
    point2 = lst[lst2[i][0]]

    sum += dist(point1,point2 )


print(sum)

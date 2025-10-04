N = int(input())

max = 0
for _ in range(N):
    cur = input()
    if cur == "/":
        print(max)
        continue

    cur = int(cur)
    print(cur)
    n_max = (cur // 10 + 1) * 10
    max = n_max if n_max > max else max

    


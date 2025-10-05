N, E = map(int, input().split())
count = 0
while E > 0:
    count += E 
    if count % N == 0:
        E += 1
    else:
        E -= 1

print(count)

def countC(s):
    count = 0
    for c in s:
        if c == "C":
            count += 1
    return count
def isC(c):
    return c == "C"

N = int(input())

G = []
count = 0
for _ in range(N):
    inp2 = input()
    inp = []
    for c in inp2:
        inp.append(c)
        if c == "C":
            count += 1
    G.append(inp)

if count % 2 == 1:
    print("impossible")
    exit()

n_linec = countC(G[-1]) < count//2
G.reverse()
c_counter = 0
line = (2 * N -1)
cur = N
index = 0
line_number = 1
print(G)
if n_linec:
    c_counter += countC(G[-1])
    for i in range(len(G[-1])):
        G[0][i] = "A"
    while c_counter < count // 2:
        index = 0
        if isC(G[line_number][0-line_number]):
            c_counter += 1;
        G[line_number][-line_number-1] = "A"
        for i in range(len(G[line_number])):
            if G[line_number][i] == "#":
                continue
            if c_counter >= count // 2:
                break
            if isC(G[line_number][i]):
                 c_counter += 1;
            G[line_number][i] = "A"
elif countC(G[-1]) == count // 2 + 1 and isC(G[0][0]) and isC(G[0][1]) and isC(G[0][-1]) and isC(G[0][-2]):
    while c_counter < count // 2:
        for i in range(len(G)):

else:
    for i in range(len(G[0])):
        if isC(G[0][i]):
            c_counter += 1
        G[0][i] = "A"
        if c_counter >= count // 2:
            break

        

    
        


print(G)
print(count)

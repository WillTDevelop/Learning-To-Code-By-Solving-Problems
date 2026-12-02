c = [1, 0, 0]
swaps = {'A': (0, 1), 'B': (1, 2), 'C': (0, 2)}

for m in input().strip():
    
    i, j = swaps[m]

    c[i], c[j] = c[j], c[i]

print(c.index(1) + 1)

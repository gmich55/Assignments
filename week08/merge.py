list01 = [1, 4, 6, 8]
list02 = [3, 5, 7, 9, 11, 15]

merged = []
i = 0
j = 0

while i < len(list01) and j < len(list02):
    if list01[i] <= list02[j]:
        merged.append(list01[i])
        i += 1
    else:
        merged.append(list02[j])
        j += 1

while i < len(list01):
    merged.append(list01[i])
    i += 1

while j < len(list02):
    merged.append(list02[j])
    j += 1

print(merged)

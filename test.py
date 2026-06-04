list1 = [1, 2, 4]
list2 = [1, 3, 4]
combined = []
i = j = 0

while i < len(list1) and j < len(list2):
    if list1[i] <= list2[j]:
        combined.append(list1[i])
        i += 1
    else:
        combined.append(list2[j])
        j += 1

combined.extend(list1[i:])
combined.extend(list2[j:])

print(combined)  # [1, 1, 2, 3, 4, 4]
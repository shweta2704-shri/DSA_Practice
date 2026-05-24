array = list(map(int, input("Enter array elements: ").split()))

count = 0
visited = []

for i in range(len(array)):

    if array[i] not in visited:

        repeat = 0

        for j in range(i + 1, len(array)):

            if array[i] == array[j]:
                repeat = 1

        if repeat == 1:
            count += 1

        visited.append(array[i])

print(count)
from math import prod

with open("input.txt", "r") as file:
    data = file.read()

data = data.split()

data = [int(i) for i in data]

frequency = {}

for num in data:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print(frequency)

data = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

data = data[:3]

answer = prod(num for num, count in data)
print(answer)
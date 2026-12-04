from collections import Counter

waypoint_sequence = "roygbv"
with open('input.txt', 'r') as file:
    sequence = list(file.read().strip())

frequency = Counter(sequence)
print(frequency)

new_waypoint_sequence = waypoint_sequence[:1] + waypoint_sequence[1:][::-1]
new_sequence = ""

for waypoint in new_waypoint_sequence:
    new_sequence += waypoint * frequency[waypoint]

print(new_sequence)



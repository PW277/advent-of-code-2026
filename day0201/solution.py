with open('input.txt', 'r') as file:
    sequence = file.read().strip()
print(sequence)
waypoints = list("roygbv")



current_index = 0
step_count = 0
for waypoint in sequence:
    target = waypoints.index(waypoint)
    if target <= current_index:
        step_count += 6 - abs(target - current_index)
    else:
        step_count += target - current_index
    current_index = target
print(step_count)


import re

with open ('input.txt', 'r') as file:
    buttons = file.read()


buttons = [x.strip('[]') for x in buttons.split()]


value = 0

reachable = {0}
current = {0}


def press_button(value, button):
    #single digit
    match = re.fullmatch(r"(\d+)", button)
    if match:
        return int(str(value) + match.group(1))

    #digit asterix
    match = re.fullmatch(r"\*(\d+)", button)
    if match:
        return value * int(match.group(1))

    #slash digit
    match = re.fullmatch(r"/(\d+)", button)
    if match:
        return int(value // int(match.group(1)))


    #digit arrow
    match = re.fullmatch(r"(\d+)->(\d+)", button)
    if match:
        return int(str(value).replace(match.group(1), match.group(2)))

    #oct
    match = re.fullmatch(r"oct", button)
    if match:
        return int(str(oct((value)))[2:])

    #bksp
    match = re.fullmatch(r"bksp", button)
    if match:
        return value //10


for _ in range(3):
    next_states = set()

    for value in current:
        for button in buttons:
            next_states.add(press_button(value, button))

    reachable.update(next_states)
    current = next_states

print(sum(reachable))








# for button in buttons:
#     press_button(value, button)


# assert press_button(0, "6") == 6
# assert press_button(12, "6") == 126
# assert press_button(123, "*11") == 1353
# assert press_button(118, "/7") == 16
# assert press_button(101, "1->8") == 808
# assert press_button(123, "oct") == 173
# assert press_button(26, "bksp") == 2
# assert press_button(2, "bksp") == 0
# assert press_button(0, "bksp") == 0
#
# print("All tests passed!")





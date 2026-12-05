import re

with open('input.txt', 'r') as file:
    buttons = file.read()

buttons = [x.strip('[]') for x in buttons.split()]

reachable = {0}
current = {0}


def press_button(value, button):
    # single digit
    match = re.fullmatch(r"(\d+)", button)
    if match:
        return int(str(value) + match.group(1))

    # digit asterisk
    match = re.fullmatch(r"\*(\d+)", button)
    if match:
        return value * int(match.group(1))

    # slash digit
    match = re.fullmatch(r"/(\d+)", button)
    if match:
        return int(value // int(match.group(1)))

    # digit arrow
    match = re.fullmatch(r"(\d+)->(\d+)", button)
    if match:
        return int(str(value).replace(match.group(1), match.group(2)))

    # oct
    match = re.fullmatch(r"oct", button)
    if match:
        return int(str(oct(value))[2:])

    # bksp
    match = re.fullmatch(r"bksp", button)
    if match:
        return value // 10


while current:
    next_states = set()

    for value in current:
        for button in buttons:
            result = press_button(value, button)

            if result <= 9999 and result not in reachable:
                next_states.add(result)
                reachable.add(result)

    current = next_states

print(sum(reachable))
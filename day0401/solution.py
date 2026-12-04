with open("input.txt", "r") as file:
    barcodes = file.read().splitlines()

instruction_count = 0

for barcode in barcodes:

    for sequence_length in range(1, len(barcode)+1):

        instruction_dict = {}
        valid = True

        for index, char in enumerate(barcode):
            if char == '?':
                continue
            instruction_slot = index % sequence_length

            if instruction_slot not in instruction_dict:
                instruction_dict[instruction_slot] = char
            elif instruction_dict[instruction_slot] != char:

                valid = False
                break
        if valid:
            #print(sequence_length)
            instruction_count += sequence_length
            break

print(instruction_count)





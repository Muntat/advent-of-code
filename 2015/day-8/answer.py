with open("puzzle-input.txt", "r") as f:
    strings = f.read()

strings = strings.split("\n")
strings.pop()

counter_total = 0
len_total = 0
total_helping_chars = 0

for i in strings:
    number_helping_characters = 0
    counter = 0
    index = 1
    while index < len(i)-1:
        if i[index] == "\\":
            if i[index+1] == "x":
                counter += 1
                index += 4
                continue
            counter += 1
            index += 2
            continue
        counter += 1
        index += 1

    for char in i:
        if char == '"' or char == "\\":
            number_helping_characters += 1
    total_helping_chars += number_helping_characters+2


    print(f"{i} code={len(i)} memory={counter} answer={len(i) - counter} helping_chars = {number_helping_characters}")
    len_total += len(i)
    counter_total += counter

answer = len_total - counter_total
print(f"Answer: {answer}")
print(f"part 2 Answer: {total_helping_chars}")
                
        

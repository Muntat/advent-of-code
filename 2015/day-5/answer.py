with open("puzzle-input.txt", "r") as f:
    strings = f.read()

strings = strings.split("\n")
strings.pop()

nice_counter = 0
nice_counter2 = 0

for string in strings:

    # part 1
    if not(("ab" in string) or ("cd" in string) or ("pq" in string) or ("xy" in string)):

        vowels_counter = 0
        for char in string:
            if vowels_counter >= 3:
                break
            if char in "aeiou":
                vowels_counter += 1
        
        if vowels_counter >= 3:
            for index1 in range(len(string)-1):
                if string[index1] == string[index1+1]:
                    nice_counter += 1
                    break

    # part 2
    rule1 = False
    rule2 = False
    for index in range(len(string)-2):
        if string[index] == string[index+2]:
            rule1 = True
            break

    for index1 in range(len(string)-3):
        if string[index1:index1+2] in string[index1+2:]:
            rule2 = True
            break
                    
    if rule1 and rule2:
        nice_counter2 += 1 

print(f"Answer: {nice_counter}")
print(f"part 2 Answer: {nice_counter2}")


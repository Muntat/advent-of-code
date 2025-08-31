import numpy as np
with open("puzzle-input.txt", "r") as f:
    data = f.read()

data = data.split("\n")
data.pop()
data = tuple(data)
light_grid = np.zeros(shape=(1000, 1000), dtype="bool")
light_grid2 = np.zeros(shape=(1000, 1000), dtype="uint32")

def toggle(start, end, array):
    array[start[0]:end[0]+1, start[1]:end[1]+1] = ~array[start[0]:end[0]+1, start[1]:end[1]+1]        

def toggle2(start, end, array):
    array[start[0]:end[0]+1, start[1]:end[1]+1] += 2

def turn_on(start, end, array):
    array[start[0]:end[0]+1, start[1]:end[1]+1] = True

def turn_on2(start, end, array):
    array[start[0]:end[0]+1, start[1]:end[1]+1] += 1


def turn_off(start, end, array):
    array[start[0]:end[0]+1, start[1]:end[1]+1] = False

def turn_off2(start, end, array):
    
    arr = array[start[0]:end[0]+1, start[1]:end[1]+1] 
    arr[arr == 0] = 0
    arr[arr != 0] -= 1

def parse_2points(ins):
    p1 = ins[0].split(",")
    p2 = ins[2].split(",")
    x1, y1 = int(p1[0]), int(p1[1])
    x2, y2 = int(p2[0]), int(p2[1])

    return ((x1, y1), (x2, y2))

for ins in data:
    if ins[1] == "o":
        unparsed_point = ins[7:].split(" ")
        start, end = parse_2points(unparsed_point)
        # light_grid[start[0]:end[0], start[1]:end[1]] = ~light_grid[start[0]:end[0], start[1]:end[1]]        
        toggle(start, end, light_grid)
        toggle2(start, end, light_grid2)
    elif ins[6] == "n":
        unparsed_point = ins[8:].split(" ")
        start, end = parse_2points(unparsed_point)
        # light_grid[start[0]:end[0], start[1]:end[1]] = True
        turn_on(start, end, light_grid)
        turn_on2(start, end, light_grid2)
    else:
        unparsed_point = ins[9:].split(" ")
        start, end = parse_2points(unparsed_point)

        # light_grid[start[0]:end[0], start[1]:end[1]] = False
        turn_off(start, end, light_grid)
        turn_off2(start, end, light_grid2)

light_counter = 0
for row in light_grid:
    for coloumn in row:
        if coloumn == True:
            light_counter += 1

total_brightness = np.sum(light_grid2)

print(f"Answer: {light_counter}")
print(f"part 2 Answer: {total_brightness}")


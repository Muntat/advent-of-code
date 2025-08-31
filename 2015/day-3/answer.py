with open("puzzle-input.txt", "r") as f:
    directions = f.read()

visited_points1 = [(0,0)]
visited_points2 = [(0,0)]

x = 0
y = 0

santa_x = 0
santa_y = 0

robo_santa_x = 0
robo_santa_y = 0

def add_if_not_visited(point, point_list):
    if point not in point_list:
        point_list.append(point)

for i in range(len(directions)):

    turn = i % 2

    if directions[i] == "^":
        y += 1
        santa_y += (1 - turn)
        robo_santa_y += turn
    elif directions[i] == "v":
        y -= 1
        santa_y -= (1 - turn)
        robo_santa_y -= turn
    elif directions[i] == ">":
        x += 1
        santa_x += (1 - turn)
        robo_santa_x += turn
    elif directions[i] == "<":
        x -= 1
        santa_x -= (1 - turn)
        robo_santa_x -= turn

    add_if_not_visited((x, y), visited_points1)

    if turn:
        add_if_not_visited((robo_santa_x, robo_santa_y), visited_points2)
    else:    
        add_if_not_visited((santa_x, santa_y), visited_points2)


print(f"Answer: {len(visited_points1)}")
print(f"part 2 Answer: {len(visited_points2)}")

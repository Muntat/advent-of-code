with open("puzzle-input.txt","r") as f:
    meaturements = f.read()

meaturements = meaturements.split("\n")
meaturements.pop()

for dis in meaturements:
    parsed_dis = dis.split(" ")
    print(f"{parsed_dis[0][0:2]}", end="")
    for space in range(int(parsed_dis[-1])):
        print("-",end="")
    print(f"{parsed_dis[2][0:2]} {parsed_dis[-1]}")

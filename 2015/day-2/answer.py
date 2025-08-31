with open("puzzle-input.txt", "r") as f:
    dimentions = f.read()
    dimentions = dimentions.split("\n")
dimentions.pop()
total_paper_area = 0
total_ribbon_length = 0
for cupe in dimentions:
    w, h, l = cupe.split("x")
    w, h, l = int(w), int(h), int(l)
    if h > w and h > l:
        extra_area = w * l
        ribbon_length = 2*(w+l)
    elif w > l:
        extra_area = h * l
        ribbon_length = 2*(h+l)
    else:
        extra_area = w * h
        ribbon_length = 2*(h+w)

    surface_area = 2*(w*h + w*l + h*l)
    total_box_paper_area = surface_area + extra_area
    total_paper_area += total_box_paper_area

    bow_length = w*h*l
    total_box_ribbon_length = ribbon_length + bow_length
    total_ribbon_length += total_box_ribbon_length

print(f"Answer: {total_paper_area}")
print(f"part 2 Answer: {total_ribbon_length}")

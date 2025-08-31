with open("puzzle-input.txt", "r") as f:
    data = f.read()

data = data.split("\n")
data.pop()

# i think it is possible to impement this tree using dictianry (hashmap)
class my_tree:
    def __init__(self, node, left=None, right=None):
        self.node = node 
        self.left = left
        self.right = right

# i think this worked beacuse [cash_dic and tree_dic] saved memory and worked as
# cach so it made the code faster and memory effecient
cach_dic = {}
tree_dic = {}
for gate in data:
    parsed = gate.split(" ")
    cach_dic[parsed[-1]] = parsed[0:-2]

def create_tree(wire_name, data=None):
    if tree_dic.get(wire_name) != None:
        return tree_dic[wire_name]
    if not cach_dic.get(wire_name):
        raise BaseException("fuck you no wire")
    input = cach_dic[wire_name]
    if len(input) == 1:
        if input[0].isdigit():
            tree_dic[wire_name] = my_tree(input[0])
        else:
            tree_dic[wire_name] = create_tree(input[0])
        return create_tree(wire_name)
    if len(input) == 2:
        if input[1].isdigit():
            tree_dic[wire_name] = my_tree("N", my_tree(input[1]))
        else:
            tree_dic[wire_name] = my_tree("N", create_tree(input[1]))
        return create_tree(wire_name)

    statment_type = input[1][0]
    first_operand = input[0]
    second_operand = input[2]

    if first_operand.isdigit() and second_operand.isdigit():
        tree_dic[wire_name] = my_tree(statment_type, my_tree(first_operand), my_tree(second_operand))
    elif not(first_operand.isdigit()) and not(second_operand.isdigit()):
        tree_dic[wire_name] = my_tree(statment_type, create_tree(first_operand), create_tree(second_operand))
    elif first_operand.isdigit():
        tree_dic[wire_name] = my_tree(statment_type, my_tree(first_operand), create_tree(second_operand))
    else:
        tree_dic[wire_name] = my_tree(statment_type, create_tree(first_operand), my_tree(second_operand))
    return create_tree(wire_name)

# recursion 
def compute(tree):
    if tree.node.isdigit():
        return int(tree.node)
    if tree.node == "N":
        return (~compute(tree.left)) & 0xffff
    left = compute(tree.left)
    right = compute(tree.right)
    if tree.node == "A":
        return  left & right
    if tree.node == "O":
        return  left | right
    if tree.node == "R":
        return  left >> right
    if tree.node == "L":
        return  (left << right) & 0xffff


# looping 
def compute_with_loop(the_tree):
    ct = the_tree
    stack = [[None, None]]
    while True:
        if ct.node.isdigit():
            return int(ct.node)
        if ct.left.node.isdigit():
            if not(ct.node == "N") and not(ct.right.node.isdigit()): # might not work might make error of None deoes not have properties of node
                stack.append([ct, "R"])
                ct = ct.right
                continue
            elif ct.node == "N":
                x = (~(int(ct.left.node))) & 0xffff
            elif ct.node == "A":
                x = int(ct.left.node) & int(ct.right.node)
            elif ct.node == "O":
                x = int(ct.left.node) | int(ct.right.node)
            elif ct.node == "R":
                x = int(ct.left.node) >> int(ct.right.node)
            elif ct.node == "L":
                x = (int(ct.left.node) << int(ct.right.node)) & 0xffff

            p, c = stack.pop()
            if not p:
                return x
            if c == "L":
                p.left = my_tree(str(x))
            else:
                p.right = my_tree(str(x))
            ct = p
            continue

        stack.append([ct, "L"])
        ct = ct.left

wire_input = input("enter a wire name: ")
print("creating the tree")
wire_tree = create_tree(wire_input)
print("done creating")
wire_value = compute_with_loop(wire_tree)
wire_value2 = compute(wire_tree)
print(f"with loops for computing and recursion for creating the tree. Answer: a={wire_value}")
print(f"with recursion for computing and creating the tree. Answer: a={wire_value2}")
tree_dic = {}
tree_dic["b"] = my_tree(f"{wire_value}")
wire_tree = create_tree(wire_input)
wire_value = compute_with_loop(wire_tree)
wire_value2 = compute(wire_tree)
print(f"with loops for computing and recursion for creating the tree. part 2 Answer: a after b override = {wire_value}")
print(f"with recursion for computing and creating the tree. part 2 Answer: a after b override ={wire_value2}")


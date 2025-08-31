from hashlib import md5

index = 1
sk = "bgvyzdsv"
p1 = True
p2 = True

while True:
    message = f"{sk}{index}".encode("utf-8")
    hash_obj = md5(message)
    hash = hash_obj.digest()
    if hash[0] == 0 and hash[1] == 0 and (hash[2] & 0xf0) == 0 and p1:
        print(f"the hash is {hash_obj.hexdigest()} and the Answer: {index}")
        p1 = False
    if hash[0] == 0 and hash[1] == 0 and hash[2] == 0 and p2:
        print(f"the hash is {hash_obj.hexdigest()} and part 2 Answer: {index}")
        p2 = False

    if not(p1 or p2):
        break
    index += 1


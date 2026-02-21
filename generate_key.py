import random
import json

cube_size = input("Select cube size: ")

if(cube_size.isdigit()):
    cube_size = int(cube_size)
    if not (cube_size % 2):
        ValueError("Cube size must be odd")

    key_constant = input(f"Select key constant between 0 and {(cube_size**3) // 128}: ")
    if (key_constant.isdigit()):
        key_constant = int(key_constant)

    keys = []

    total_keys = (cube_size**3 % 128 + key_constant * 128)

    while(1):
        random_number = random.randint(1, cube_size**3+1)
        if random_number not in keys:
            keys.append(random_number)
        keys_length = len(keys)
        if(keys_length == total_keys):
            break
        if(keys_length % 128 == 0):
            print(f"Generated {keys_length/total_keys*100}% of the keys")

    object = {
        "csize": cube_size,
        "kconstant": key_constant,
        "ksize": len(keys),
        "keys": keys
    }

    with open(f"key.json", "w") as f:
        json.dump(object, f)
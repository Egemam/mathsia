import generate_cube
import json

cube_size = 127

def row_major_order(cube):
    result = []
    for layer in cube:
        for row in layer:
            for element in row:
                result.append(element)
    return result

def apply_key(array, keyfile):
    with open(keyfile) as f:
        key_data = json.load(f)
    if (len(array) != key_data["csize"]**3):
        raise ValueError("Array size does not match key cube size")
    keys = key_data["keys"]
    return [cell for cell in array if cell not in keys]

cube = generate_cube.generate_cube(cube_size)

array = row_major_order(cube)

print(apply_key(array,"key.json"))
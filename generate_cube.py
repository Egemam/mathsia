def generate_cube(size):
    if(not size % 2):
        ValueError("Size must be odd")
    cube = [[[0 for _ in range(size)] for _ in range(size)] for _ in range(size)]  # Initialize the outer list for layers
    for i in range(size):
        for j in range(size):
            for k in range(size):
                a = (i-j+k-1) % size
                b = (i-j-k) % size
                c = (i+j+k-2) % size
                cube[i][j][k] = (a*size*size + b*size + c + 1)  # Initialize with 0 or any default value
            print(f"Finished layer {j+1}")
        print(f"Finished column: {i+1}")
    return cube

if __name__ == '__main__':
    cube = generate_cube(12099)

    for layer in cube:
        for row in layer:
            print(sum(row))
        print()  # Print a blank line between layers
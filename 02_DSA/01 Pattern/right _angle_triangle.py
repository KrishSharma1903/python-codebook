def generate_triangle(n):
    lst = []
    for i in range(n):
        lst.append("*"*(i+1))
    return lst

print(generate_triangle(3))
def generate_inverted_triangle(n):
    lst = []
    for i in range(n,0,-1):
        lst.append("*" *i)
    return lst

print(generate_inverted_triangle(3))
def generate_hollow_inverted_right_angled_triangle(n):
    if 1 <= n <= 100:
        lst = []
        for i in range(n,0,-1):
            if i<3 or i==n:
                lst.append("*"*(i))
            else:
                spaces = " "*(i-2)
                lst.append("*"+spaces+"*")
    return lst

print(generate_hollow_inverted_right_angled_triangle(4))
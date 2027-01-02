def generate_number_triangle(n):
    lst =[]
    if 1 <= n <= 100:
        for i in range(1,n+1):
            lst.append(str(i)*i)
        return lst

print(generate_number_triangle(5))
    

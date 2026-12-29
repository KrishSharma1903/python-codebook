def rectangle(n,m):
    lst=[]
    if 1 <= n and m <= 100:
        for _ in range(n):
            lst.append("*"*m)
        return lst
print(rectangle(4,5))
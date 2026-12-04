def rotate_list(lst,k):
    n = len(lst)
    if n == 0:
        return 0

    k = k%n

    for _ in range(k):
        last = lst.pop()
        lst.insert(0,last)
    return lst

print(rotate_list([1,2,3,4,5],3))


def generate_pyramid(n):
    lst = []

    for i in range(1, n + 1):
        spaces = " " * (n - i)
        stars = "*" * (2 * i - 1)
        lst.append(spaces + stars + spaces)

    return lst


print(generate_pyramid(3))
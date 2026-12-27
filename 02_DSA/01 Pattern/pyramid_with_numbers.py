def generate_number_pyramid(n):
    pyramid = []

    for i in range(1, n + 1):
        spaces = ' ' * (n - i)
        numbers = ' '.join(str(x) for x in range(1, i + 1))
        pyramid.append(spaces + numbers + spaces)

    return pyramid

print(generate_number_pyramid(3))
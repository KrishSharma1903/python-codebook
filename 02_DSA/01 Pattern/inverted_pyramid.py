def generate_inverted_pyramid(n):
    pyramid = []

    for i in range(1, n + 1):
        stars = '*' * (2 * (n - i + 1) - 1)
        spaces = ' ' * (i - 1)
        pyramid.append(spaces + stars + spaces)
    return pyramid

print(generate_inverted_pyramid(3))
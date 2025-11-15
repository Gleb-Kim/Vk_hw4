def max_min_multiplication(data: list[int]) -> int:
    if len(data) < 3:
        return -1
    min_index = 1
    max_index = 2
    i = 1
    while i < len(data):
        min_index = i
        if 2 * i + 1 < len(data) and data[2 * i + 1] is None:
            break
        i = 2 * i + 1
    i = 2
    while i < len(data):
        max_index = i
        if 2 * i + 2 < len(data) and data[2 * i + 2] is None:
            break
        i = 2 * i + 2
    return data[min_index] * data[max_index]


mas = [
    16,
    12, 18,
    11, 15, 17, 21,
    None, None, None, None, None, None, 19, 24
]
print(max_min_multiplication(mas))

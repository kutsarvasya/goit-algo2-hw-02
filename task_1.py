import re
from unittest import result


def find_min_max(arr):

    if len(arr) == 1:
        return arr[0], arr[0]

    if len(arr) == 2:
        if arr[0] < arr[1]:
            return arr[0], arr[1]
        else:
            return arr[1], arr[0]

    mid = len(arr) // 2

    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)

    return overall_min, overall_max


numbers = [3, 5, 1, 8, 2, 9, -4, 7]
result = find_min_max(numbers)

print(result)

def sum_of_squares(nums):
    total = 0
    for n in nums:
        total += n * n
    return total

arr = [1, 2, 3, 4]
print(sum_of_squares(arr))

# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.


from functools import reduce

nums = [12, 45, 7, 89, 23]
maximum = reduce(lambda a, b: a if a > b else b, nums)
print(maximum)  # 89
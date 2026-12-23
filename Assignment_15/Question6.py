# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.


from functools import reduce

nums = [12, 45, 7, 89, 23]
minimum = reduce(lambda a, b: a if a < b else b, nums)
print(minimum)  # 7
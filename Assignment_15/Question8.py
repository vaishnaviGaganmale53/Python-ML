# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

nums = [10, 15, 30, 45, 50, 60]
div_3_5 = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, nums))
print(div_3_5)  # [15, 30, 45, 60]
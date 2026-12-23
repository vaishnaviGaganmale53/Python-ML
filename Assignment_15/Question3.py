# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

nums = [1, 2, 3, 4, 5, 6]
odds = list(filter(lambda x: x % 2 != 0, nums))
print(odds)  # [1, 3, 5]
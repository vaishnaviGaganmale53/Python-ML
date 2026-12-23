# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

words = ["cat", "python", "ai", "machine", "code", "lambda"]
long_words = list(filter(lambda s: len(s) > 5, words))
print(long_words)  # ['python', 'machine', 'lambda']
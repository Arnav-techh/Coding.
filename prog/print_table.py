def multiplication_table(n):
    return [n * i for i in range(1, 11)]


n = int(input())
result = multiplication_table(n)
print(*result)

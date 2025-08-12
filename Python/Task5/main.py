import re

# Read dimensions
n, m = map(int, input().split())

# Read the matrix
matrix = [input() for _ in range(n)]

# Read column-wise
decoded = ''.join(matrix[row][col] for col in range(m) for row in range(n))

# Replace unwanted patterns:
# 1. Keep everything as is initially
# 2. Replace any sequence of non-alphanumerics between alphanumerics with a space
result = re.sub(r'(?<=\w)[^a-zA-Z0-9]+(?=\w)', ' ', decoded)

print(result)

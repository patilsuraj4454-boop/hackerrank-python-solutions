# Matrix Script
# https://www.hackerrank.com/challenges/matrix-script/problem
# Score: 100/100

import re
n,m=map(int,input().split())
matrix=[input() for _ in range(n)]
decoded=''.join(matrix[i][j] for j in range(m) for i in range(n));print(re.sub(r'(?<=\w)[^\w]+(?=\w)',' ',decoded))

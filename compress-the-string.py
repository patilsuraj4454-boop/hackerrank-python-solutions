# Compress the String!
# https://www.hackerrank.com/challenges/compress-the-string/problem
# Score: 20/20

from itertools import groupby;print(*[(len(list(g)),int(k)) for k,g in groupby(input())])

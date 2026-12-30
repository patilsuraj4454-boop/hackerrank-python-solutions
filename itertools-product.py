# itertools.product()
# https://www.hackerrank.com/challenges/itertools-product/problem
# Score: 10/10

from itertools import product;a=list(map(int,input().split()));b=list(map(int,input().split()));print(*product(a,b))

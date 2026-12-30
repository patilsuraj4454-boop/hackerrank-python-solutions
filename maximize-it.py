# Maximize It!
# https://www.hackerrank.com/challenges/maximize-it/problem
# Score: 50/50

from itertools import product;k,m=map(int,input().split());l=[list(map(int,input().split()))[1:] for _ in range(k)];print(max(sum(x*x for x in p)%m for p in product(*l)))

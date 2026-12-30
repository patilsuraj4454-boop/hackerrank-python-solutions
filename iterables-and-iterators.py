# Iterables and Iterators
# https://www.hackerrank.com/challenges/iterables-and-iterators/problem
# Score: 40/40

from itertools import combinations;input();a=input().split();k=int(input());c=list(combinations(a,k));print(sum('a' in x for x in c)/len(c))

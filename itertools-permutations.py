# itertools.permutations()
# https://www.hackerrank.com/challenges/itertools-permutations/problem
# Score: 10/10

from itertools import permutations;s,k=input().split();[print(''.join(p)) for p in permutations(sorted(s),int(k))]

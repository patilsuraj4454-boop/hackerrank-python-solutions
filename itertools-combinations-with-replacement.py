# itertools.combinations_with_replacement()
# https://www.hackerrank.com/challenges/itertools-combinations-with-replacement/problem
# Score: 10/10

from itertools import combinations_with_replacement;s,k=input().split();[print(''.join(c)) for c in combinations_with_replacement(sorted(s),int(k))]

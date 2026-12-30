# itertools.combinations()
# https://www.hackerrank.com/challenges/itertools-combinations/problem
# Score: 10/10

from itertools import combinations;s,k=input().split();[print(''.join(c)) for i in range(1,int(k)+1) for c in combinations(sorted(s),i)]

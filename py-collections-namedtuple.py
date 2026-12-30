# Collections.namedtuple()
# https://www.hackerrank.com/challenges/py-collections-namedtuple/problem
# Score: 20/20

n=int(input());i=input().split().index('MARKS');print(f"{sum(float(input().split()[i]) for _ in range(n))/n:.2f}")

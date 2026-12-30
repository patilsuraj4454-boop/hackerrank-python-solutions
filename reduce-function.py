# Reduce Function
# https://www.hackerrank.com/challenges/reduce-function/problem
# Score: 30/30

from fractions import Fraction;from functools import reduce;t=reduce(lambda x,y:x*y,[Fraction(*map(int,input().split())) for _ in range(int(input()))]);print(t.numerator,t.denominator)

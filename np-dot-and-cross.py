# Dot and Cross
# https://www.hackerrank.com/challenges/np-dot-and-cross/problem
# Score: 20/20

import numpy;n=int(input());a=numpy.array([input().split() for _ in range(n)],int);b=numpy.array([input().split() for _ in range(n)],int);print(numpy.dot(a,b))

# Transpose and Flatten
# https://www.hackerrank.com/challenges/np-transpose-and-flatten/problem
# Score: 20/20

import numpy;n,m=map(int,input().split());a=numpy.array([input().split() for _ in range(n)],int);print(numpy.transpose(a));print(a.flatten())

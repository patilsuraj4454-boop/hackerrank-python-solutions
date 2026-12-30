# Sum and Prod
# https://www.hackerrank.com/challenges/np-sum-and-prod/problem
# Score: 20/20

import numpy;n,m=map(int,input().split());a=numpy.array([input().split() for _ in range(n)],int);print(numpy.prod(numpy.sum(a,axis=0)))

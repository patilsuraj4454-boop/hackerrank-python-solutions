# Nested Lists
# https://www.hackerrank.com/challenges/nested-list/problem
# Score: 10/10

r=[[input(),float(input())] for _ in range(int(input()))]
s=sorted(set(x[1] for x in r))[1]
for name in sorted(x[0] for x in r if x[1]==s): print(name)

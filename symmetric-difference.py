# Symmetric Difference
# https://www.hackerrank.com/challenges/symmetric-difference/problem
# Score: 10/10

input();a=set(map(int,input().split()));input();b=set(map(int,input().split()));[print(x) for x in sorted(a^b)]

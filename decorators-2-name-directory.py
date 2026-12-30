# Decorators 2 - Name Directory
# https://www.hackerrank.com/challenges/decorators-2-name-directory/problem
# Score: 30/30

exec(chr(10).join(['p=[input().split() for _ in range(int(input()))]','for a,b,age,s in sorted(p,key=lambda x:int(x[2])):print(("Mr." if s=="M" else "Ms."),a,b)']))

# Athlete Sort
# https://www.hackerrank.com/challenges/python-sort-sort/problem
# Score: 30/30

exec(chr(10).join(['n,m=map(int,input().split())','r=[list(map(int,input().split())) for _ in range(n)];k=int(input())','for row in sorted(r,key=lambda x:x[k]):print(*row)']))

# DefaultDict Tutorial
# https://www.hackerrank.com/challenges/py-collections-defaultdict/problem
# Score: 20/20

exec(chr(10).join(['from collections import defaultdict','n,m=map(int,input().split())','d=defaultdict(list)','for i in range(n):d[input()].append(i+1)','for _ in range(m):print(*d.get(input(),[-1]))']))

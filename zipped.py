# Zipped!
# https://www.hackerrank.com/challenges/zipped/problem
# Score: 10/10

n,x=map(int,input().split());r=[list(map(float,input().split())) for _ in range(x)];[print(sum(c)/x) for c in zip(*r)]

# Finding the percentage
# https://www.hackerrank.com/challenges/finding-the-percentage/problem
# Score: 10/10

d={}
for _ in range(int(input())):
 p=input().split();d[p[0]]=list(map(float,p[1:]))
q=input();print(f"{sum(d[q])/len(d[q]):.2f}")

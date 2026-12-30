# No Idea!
# https://www.hackerrank.com/challenges/no-idea/problem
# Score: 50/50

n,m=map(int,input().split());a=list(map(int,input().split()));A=set(map(int,input().split()));B=set(map(int,input().split()));print(sum((x in A)-(x in B) for x in a))

# The Captain's Room
# https://www.hackerrank.com/challenges/py-the-captains-room/problem
# Score: 10/10

k=int(input());a=list(map(int,input().split()));print((sum(set(a))*k-sum(a))//(k-1))

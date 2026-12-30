# Find the Runner-Up Score!
# https://www.hackerrank.com/challenges/find-second-maximum-number-in-a-list/problem
# Score: 10/10

n=int(input());a=list(map(int,input().split()))
print(sorted(set(a))[-2])

# Lists
# https://www.hackerrank.com/challenges/python-lists/problem
# Score: 10/10

a=[]
for _ in range(int(input())):
 p=input().split();c=p[0]
 if c=='print': print(a)
 elif c=='insert': a.insert(int(p[1]),int(p[2]))
 elif c=='remove': a.remove(int(p[1]))
 elif c=='append': a.append(int(p[1]))
 elif c=='sort': a.sort()
 elif c=='pop': a.pop()
 elif c=='reverse': a.reverse()

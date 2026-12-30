# ginortS
# https://www.hackerrank.com/challenges/ginorts/problem
# Score: 40/40

print(*sorted(input(),key=lambda c:(c.isdigit()*2+(c.isupper() or c.isdigit() and int(c)%2==0),c)),sep='')

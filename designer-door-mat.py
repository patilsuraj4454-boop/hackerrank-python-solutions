# Designer Door Mat
# https://www.hackerrank.com/challenges/designer-door-mat/problem
# Score: 10/10

n,m=map(int,input().split());[print(((chr(46)+chr(124)+chr(46))*(2*i+1)).center(m,chr(45))) for i in range(n//2)];print((chr(87)+chr(69)+chr(76)+chr(67)+chr(79)+chr(77)+chr(69)).center(m,chr(45)));[print(((chr(46)+chr(124)+chr(46))*(2*i+1)).center(m,chr(45))) for i in range(n//2-1,-1,-1)]

# Classes: Find the Torsional Angle
# https://www.hackerrank.com/challenges/class-2-find-the-torsional-angle/problem
# Score: 20/20

import math
p=[list(map(float,input().split())) for _ in range(4)]
sub=lambda a,b:[a[i]-b[i] for i in range(3)]
cross=lambda a,b:[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
x=cross(sub(p[1],p[0]),sub(p[2],p[1]));y=cross(sub(p[2],p[1]),sub(p[3],p[2]))
dot=sum(x[i]*y[i] for i in range(3));nx=math.sqrt(sum(v*v for v in x));ny=math.sqrt(sum(v*v for v in y))
print(f"{math.degrees(math.acos(dot/(nx*ny))):.2f}")

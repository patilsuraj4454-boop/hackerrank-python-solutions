# Company Logo
# https://www.hackerrank.com/challenges/most-commons/problem
# Score: 30/30

from collections import Counter;c=Counter(input());[print(k,v) for k,v in sorted(c.items(),key=lambda x:(-x[1],x[0]))[:3]]

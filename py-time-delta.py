# Time Delta
# https://www.hackerrank.com/challenges/py-time-delta/problem
# Score: 30/30

from datetime import datetime;f='%a %d %b %Y %H:%M:%S %z';[print(int(abs((datetime.strptime(input(),f)-datetime.strptime(input(),f)).total_seconds()))) for _ in range(int(input()))]

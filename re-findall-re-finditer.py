# Re.findall() & Re.finditer()
# https://www.hackerrank.com/challenges/re-findall-re-finditer/problem
# Score: 20/20

import re;m=re.findall(r'(?<=[QWRTYPSDFGHJKLZXCVBNMqwrtypsdfghjklzxcvbnm])[AEIOUaeiou]{2,}(?=[QWRTYPSDFGHJKLZXCVBNMqwrtypsdfghjklzxcvbnm])',input());print(chr(10).join(m) if m else -1)

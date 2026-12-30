# Validating phone numbers
# https://www.hackerrank.com/challenges/validating-the-phone-number/problem
# Score: 20/20

import re;[print('YES' if re.match(r'^[789][0-9]{9}$',input()) else 'NO') for _ in range(int(input()))]

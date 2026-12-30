# Introduction to Regex
# https://www.hackerrank.com/challenges/introduction-to-regex/problem
# Score: 20/20

import re;[print(bool(re.match(r'^[+-]?[0-9]*\.[0-9]+$',input()))) for _ in range(int(input()))]

# Validating Email Addresses With a Filter
# https://www.hackerrank.com/challenges/validate-list-of-email-address-with-filter/problem
# Score: 20/20

import re;print(sorted([s for s in [input() for _ in range(int(input()))] if re.match(r'^[\w-]+@[A-Za-z0-9]+\.[A-Za-z]{1,3}$',s)]))

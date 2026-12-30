# Group(), Groups() & Groupdict()
# https://www.hackerrank.com/challenges/re-group-groups/problem
# Score: 20/20

import re;m=re.search(r'([A-Za-z0-9])\1',input());print(m.group(1) if m else -1)

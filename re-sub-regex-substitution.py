# Regex Substitution
# https://www.hackerrank.com/challenges/re-sub-regex-substitution/problem
# Score: 20/20

import re
for _ in range(int(input())):
 s=input()
 s=re.sub(r'(?<= )&&(?= )','and',s);s=re.sub(r'(?<= )\|\|(?= )','or',s)
 print(s)

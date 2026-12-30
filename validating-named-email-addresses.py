# Validating and Parsing Email Addresses
# https://www.hackerrank.com/challenges/validating-named-email-addresses/problem
# Score: 20/20

import re,email.utils
for _ in range(int(input())):
 s=input();name,addr=email.utils.parseaddr(s)
 if re.match(r'^[A-Za-z][A-Za-z0-9._-]*@[A-Za-z]+\.[A-Za-z]{1,3}$',addr):print(email.utils.formataddr((name,addr)))

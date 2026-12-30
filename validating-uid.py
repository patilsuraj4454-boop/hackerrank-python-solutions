# Validating UID
# https://www.hackerrank.com/challenges/validating-uid/problem
# Score: 40/40

exec(chr(10).join(['for _ in range(int(input())):',' s=input();ok=len(s)==10 and s.isalnum() and len(set(s))==10 and sum(c.isupper() for c in s)>=2 and sum(c.isdigit() for c in s)>=3',' print("Valid" if ok else "Invalid")']))

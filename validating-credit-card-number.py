# Validating Credit Card Numbers
# https://www.hackerrank.com/challenges/validating-credit-card-number/problem
# Score: 40/40

exec(chr(10).join(['import re','for _ in range(int(input())):',' s=input();ok=bool(re.match(r"^[456][0-9]{15}$|^[456][0-9]{3}(-[0-9]{4}){3}$",s)) and not re.search(r"([0-9])\\1{3}",s.replace("-",""))',' print("Valid" if ok else "Invalid")']))

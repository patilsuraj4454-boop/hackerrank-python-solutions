# Piling Up!
# https://www.hackerrank.com/challenges/piling-up/problem
# Score: 50/50

exec(chr(10).join(['for _ in range(int(input())):',' input();a=list(map(int,input().split()));i=0;j=len(a)-1;top=10**18;ok=1',' while i<=j:','  x=max(a[i],a[j])','  if x>top:ok=0;break','  top=x','  if a[i]>=a[j]:i+=1','  else:j-=1',' print("Yes" if ok else "No")']))

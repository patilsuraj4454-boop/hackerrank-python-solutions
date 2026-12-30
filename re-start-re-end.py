# Re.start() & Re.end()
# https://www.hackerrank.com/challenges/re-start-re-end/problem
# Score: 20/20

exec(chr(10).join(['import re','s=input();k=input();m=list(re.finditer(r"(?="+re.escape(k)+")",s))','for x in m:print((x.start(),x.start()+len(k)-1))','if not m:print((-1,-1))']))

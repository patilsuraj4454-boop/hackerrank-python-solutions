# XML2 - Find the Maximum Depth
# https://www.hackerrank.com/challenges/xml2-find-the-maximum-depth/problem
# Score: 20/20

exec(chr(10).join(['import xml.etree.ElementTree as et','n=int(input());r=et.fromstring(chr(10).join(input() for _ in range(n)))','def d(e):return 0 if len(e)==0 else 1+max(d(c) for c in e)','print(d(r))']))

# HTML Parser - Part 2
# https://www.hackerrank.com/challenges/html-parser-part-2/problem
# Score: 30/30

exec(chr(10).join(['from html.parser import HTMLParser','class P(HTMLParser):',' def handle_comment(self,d):','  print(">>> Multi-line Comment" if chr(10) in d else ">>> Single-line Comment");print(d)',' def handle_data(self,d):','  if d.strip():print(">>> Data");print(d)','n=int(input());P().feed(chr(10).join(input() for _ in range(n)))']))

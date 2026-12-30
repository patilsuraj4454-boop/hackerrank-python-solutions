# Detect HTML Tags, Attributes and Attribute Values
# https://www.hackerrank.com/challenges/detect-html-tags-attributes-and-attribute-values/problem
# Score: 30/30

exec(chr(10).join(['from html.parser import HTMLParser','class P(HTMLParser):',' def out(self,t,a):','  print(t)','  for x,v in a:print("->",x,">",v)',' def handle_starttag(self,t,a):self.out(t,a)',' def handle_startendtag(self,t,a):self.out(t,a)','n=int(input());P().feed(chr(10).join(input() for _ in range(n)))']))

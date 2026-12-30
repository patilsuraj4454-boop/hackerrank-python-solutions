# XML 1 - Find the Score
# https://www.hackerrank.com/challenges/xml-1-find-the-score/problem
# Score: 20/20

import xml.etree.ElementTree as et;n=int(input());r=et.fromstring(chr(10).join(input() for _ in range(n)));print(sum(len(e.attrib) for e in r.iter()))

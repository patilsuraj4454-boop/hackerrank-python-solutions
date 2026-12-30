# Capitalize!
# https://www.hackerrank.com/challenges/capitalize/problem
# Score: 20/20

s=input();print(chr(32).join(w[:1].upper()+w[1:] for w in s.split(chr(32))))

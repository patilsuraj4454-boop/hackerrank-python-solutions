# Text Wrap
# https://www.hackerrank.com/challenges/text-wrap/problem
# Score: 10/10

s=input();w=int(input());print(chr(10).join(s[i:i+w] for i in range(0,len(s),w)))

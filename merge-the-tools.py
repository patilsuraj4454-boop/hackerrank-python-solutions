# Merge the Tools!
# https://www.hackerrank.com/challenges/merge-the-tools/problem
# Score: 40/40

s=input();k=int(input());[print(''.join(dict.fromkeys(s[i:i+k]))) for i in range(0,len(s),k)]

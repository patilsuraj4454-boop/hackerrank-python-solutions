# Find a string
# https://www.hackerrank.com/challenges/find-a-string/problem
# Score: 10/10

def count_substring(string, sub_string):
    return sum(string[i:].startswith(sub_string) for i in range(len(string)))

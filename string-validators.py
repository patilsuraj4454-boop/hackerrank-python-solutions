# String Validators
# https://www.hackerrank.com/challenges/string-validators/problem
# Score: 10/10

if __name__ == '__main__':
    s = input()
    for f in [str.isalnum,str.isalpha,str.isdigit,str.islower,str.isupper]:print(any(map(f,s)))

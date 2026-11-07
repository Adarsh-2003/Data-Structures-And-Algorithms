num = 1234
rev_num = 0

while (num != 0):
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10 # floor division = //
print(rev_num)

# % gets the remainder



n = 3421
res = 0

while n > 0:
    ld = n % 10 # get the remainder i.e ld
    res = res * 10 + ld    # ld -> last digit
    n = n // 10 # reduce the num, cut the last digit
print(res)

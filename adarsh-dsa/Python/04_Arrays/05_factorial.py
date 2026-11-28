# Print numbers from 1 to 10 without using any loops


def nums(i,n):
    if i > n: #base condition
        return
    print(i)
    nums(i+1,n) #increase i with every step


nums(1,20)


def fact(sum,i,n):
    if i > n:
        print(sum)
        return
    fact()

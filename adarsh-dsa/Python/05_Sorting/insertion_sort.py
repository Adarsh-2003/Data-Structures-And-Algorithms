# Reverse an array with recursion
nums=[1,4,56,64,3,4,6,4,9]
def revArr(nums, left, right):
    if left >= right:
        print(nums)
        return
    nums[left], nums[right] = nums[right], nums[left]
    revArr(nums,left+1, right-1)


revArr(nums,0,8)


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

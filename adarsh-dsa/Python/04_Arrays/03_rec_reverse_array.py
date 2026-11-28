# Reverse an array with recursion
nums=[1,4,56,64,3,4,6,4,9]
def revArr(nums, left, right):
    if left >= right:
        print(nums)
        return
    nums[left], nums[right] = nums[right], nums[left]
    revArr(nums,left+1, right-1)


revArr(nums,0,8)
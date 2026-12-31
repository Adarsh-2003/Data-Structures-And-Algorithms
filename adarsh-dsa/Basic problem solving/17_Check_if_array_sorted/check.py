# nums = [22,45,11,4,2,-11,-44,99]
nums = [1,11,12,13,14,14.15]
sorted = True
n = len(nums)
for i in range(0,n-1):
    if nums[i] > nums[i+1]:
        sorted = False
        break
print(sorted)
# Traversing an array
nums = [1,2,3,4]
# 3 ways to traverse

# 1. When only values are required:

for value in nums:
    print(value)

# 2.When the index is required

for i in range(len(nums)):
    print(i, nums[i])

#     3.When both is req.

for i, value in enumerate(nums):
    print(i, value)


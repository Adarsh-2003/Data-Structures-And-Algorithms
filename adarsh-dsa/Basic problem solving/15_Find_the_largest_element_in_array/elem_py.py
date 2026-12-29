nums = [22,45,11,4,2,-11,-44,99]
largest = nums[0]
# print(largest)
for num in nums:
    if num > largest:
        largest = num

print(largest)

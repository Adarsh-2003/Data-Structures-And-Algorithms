nums = [22,45,11,4,2,-11,-44,99]
largest = float("-inf")
s_largest = float("-inf")

for num in nums:
    largest = max(largest, num)

for num in nums:
    if num > s_largest and num != largest:
        s_largest = num

print(s_largest)
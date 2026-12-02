nums = [21,11,23,45,87,43,21,77,99]
print("before_sort : ", nums)
def select_sort(nums):
    n=len(nums)
    for i in range(0,n):
        min_index = i # point the min index to i
        for j in range(i+1,n): # 2nd index from i
            if nums[j] < nums[min_index]:
                min_index = j
        nums[i], nums[min_index] = nums[min_index], nums[i]
    print("after sort : ",nums)


select_sort(nums)




# Initialize a pointer i at the start of the array.


# Assume the element at index i is the minimum (min_index = i).


# Use a pointer j to scan through the unsorted portion
# (from i + 1 to the end of the array).


# If an element smaller than the current minimum is found,
# update min_index to the index of that smaller element.


# After scanning the unsorted portion, swap the element at i
# with the element at min_index.


# Move i forward and repeat until the entire array is sorted.

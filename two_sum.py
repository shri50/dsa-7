# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order.

 

# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:

# Input: nums = [3,3], target = 6
# Output: [0,1]


def two_sum(array_list,target):
    """
    Docstring for two_sum
    
    :param array_list: Description
    """

    for i in range(len(array_list)):
        for j in range(i+1, len(array_list)):

            if array_list[i] + array_list[j] == target:
                return [i,j]


print(two_sum([3,2,4],6)) 
print(two_sum([2,7,11,15],9))
print(two_sum([3,3],6))
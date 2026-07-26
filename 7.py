# Majority element

nums = [1,2,3,1,2,2,3,3,2,1,2,1,2,2,2,2,2,2,2]
#
# def majority_element(nums):
#     n = len(nums)
#     for i in range(0,n):
#         count = 0
#         for j in range(n):
#             if nums[i] == nums[j]:
#                 count += 1
#         if count > n//2:
#             return nums[i]
#     return -1
#
# print(majority_element(nums))

#Better

#Using dictionary
#
# def majority_element(nums):
#     n = len(nums)
#     hash_map = {}
#     for num in nums:
#         hash_map[num] = hash_map.get(num, 0) + 1
#     for num,freq in hash_map.items():
#         if freq > n//2:
#             return num
#
#
# print(majority_element(nums))
#
#---------------------------------------------------------------------------------------

def majorityElement( nums) -> int:
    candidate = nums[0]   # potential majority element
    count = 0             # vote balance

    for i in range(0, len(nums)):
        if count == 0:            # no current leader
            candidate = nums[i]
            count = 1             # start fresh vote
        elif nums[i] == candidate:
            count += 1            # same as leader → gain vote
        else:
            count -= 1            # different → lose vote

    return candidate              # guaranteed to be majority
print(majorityElement(nums))

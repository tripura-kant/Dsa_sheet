# Intersection of Two Arrays II - https://leetcode.com/problems/intersection-of-two-arrays-ii/

nums1 = [1, 2, 2, 1,3]
nums2 = [2, 3]


def intersection(nums1, nums2):
    result = []
    for num in nums1:
        if num in nums2:
            result.append(num)
    return result


print(intersection(nums1, nums2))

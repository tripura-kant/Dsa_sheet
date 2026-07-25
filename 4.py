# Contains Duplicate

nums = [1,2,3]

def containsDuplicate(nums):
    n = len(nums)
    result = {}
    for i in range(0,n):
        if nums[i] in result:
            return True
        result[nums[i]] = 1
    return False    

print(containsDuplicate(nums))


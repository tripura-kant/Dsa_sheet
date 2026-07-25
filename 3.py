# Two Sum
nums = [2,7,11,15]
target = 17


def twosum(nums, target):
    n = len(nums)
    hash_map = {}
    for i in range(0,n):
        remaining = target - nums[i]
        if remaining in hash_map:
            return [hash_map[remaining] , i]
        hash_map[nums[i]] = i


print(twosum(nums, target))

# 169. Majority Element

nums = [2,1,1,1,1,2,2,2,2,2,2]

def maxority(nums):
    hash_map = {}
    for num in nums:
        if num in hash_map:
            hash_map[num] += 1
        else:
            hash_map[num] = 1
    return max(hash_map, key=hash_map.get)

print(maxority(nums))    
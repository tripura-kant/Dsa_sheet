    # Store frequeancy in dictionary

nums = [2, 2,1,2,1,5,5]

n = len(nums)
hash_map = {}

for i in range(n):
    if nums[i] in hash_map:
        hash_map[nums[i]] += 1
    else:
        hash_map[nums[i]] = 1

print(hash_map)

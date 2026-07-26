# Move Zeros

nums = [0,1,0,3,12]

# def move_zeros(nums):
#     n = len(nums)
#     temp = []
#     for num in nums:
#         if num != 0:
#             temp.append(num)
#     for i in range(len(temp),  n):
#         temp.append(0)
#     return temp
# print(move_zeros(nums))


def move_zeros(nums):
    if len(nums) == 1:
        return
    i = 0
    while i < len(nums):
        if nums[i] == 0:
            break
        i += 1
    else:
        return

    j = i + 1
    while j < len(nums):
        if nums[j] != 0:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
        j += 1
    return nums
print(move_zeros(nums))

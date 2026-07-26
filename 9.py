# Move Zeros

nums = [0,1,0,3,12]

def move_zeros(nums):
    n = len(nums)
    temp = []
    for num in nums:
        if num != 0:
            temp.append(num)
    for i in range(len(temp),  n):
        temp.append(0)
    return temp
print(move_zeros(nums))

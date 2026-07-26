# single element
nums = [1,2,2]
# def singleNumber(self, nums: List[int]) -> int:
#     freq_map = {}
#     for num in nums:
#         freq_map[num] = freq_map.get(num, 0) + 1
#
#
#     for k, v in freq_map.items():
#         if v == 1:
#             return k
#
# print(singleNumber(nums))
#

def single_element(nums):
    result = 0
    for num in nums:
        result ^= num
    return result

print(single_element(nums))

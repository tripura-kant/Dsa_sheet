# Code and debug

from typing import List

class Solution:
    def largest(self, arr: List[int]) -> int:
        maxi = arr[0]
        for i in range(len(arr)):
            if arr[i] > maxi:
                maxi = arr[i]
        return maxi


if __name__ == "__main__":
    nums = [3, 7, 1, 9, 4, 2]
    sol = Solution()
    result = sol.largest(nums)
    print(f"List: {nums}")
    print(f"Largest: {result}")

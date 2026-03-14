from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_set = {}
        for i, v in enumerate(nums):
            if target - v in hash_set:
                return [hash_set[target - v], i]
            hash_set[v] = i
        return []


if __name__ == "__main__":
    obj = Solution()  
    nums = [2, 7, 11, 15]
    target = 9

    result = obj.twoSum(nums, target)  
    print(result)  # Output: [0, 1]
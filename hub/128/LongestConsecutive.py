from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        for num in set(nums):
            if num - 1 not in nums:
                current_num = num
                current_length = 1
                
                while current_num + 1 in nums:
                    current_num += 1
                    current_length += 1
                
                max_length = max(max_length, current_length)
        return max_length
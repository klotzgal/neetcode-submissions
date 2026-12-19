class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)

        while r - l > 1:
            m = (l + r) // 2

            if nums[m] <= nums[0]:
                r = m
            else:
                l = m
        
        return nums[(l + 1) % len(nums)]
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)

        while r - l > 1:
            m = (r + l) // 2
            if target >= nums[m]:
                l = m
            else:
                r = m

        return l if nums[l] == target else -1
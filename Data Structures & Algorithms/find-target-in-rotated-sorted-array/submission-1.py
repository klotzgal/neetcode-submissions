class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)

        while r - l > 1:
            m = (l + r) // 2

            if nums[m] <= nums[0]:
                r = m
            else:
                l = m

        ofset = l + 1
        nums = nums[ofset:] + nums[:ofset]

        l, r = 0, len(nums)

        while r - l > 1:
            m = (l + r) // 2

            if nums[m] <= target:
                l = m
            else:
                r = m

        return (l + ofset) % len(nums) if nums[l] == target else -1



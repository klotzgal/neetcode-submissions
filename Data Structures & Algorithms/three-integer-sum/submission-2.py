class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            p1, p2 = i + 1, len(nums) - 1
            while p1 < p2:
                if nums[i] + nums[p1] + nums[p2] == 0:
                    if [nums[i], nums[p1], nums[p2]] not in result:
                        result.append([nums[i], nums[p1], nums[p2]])
                    p1 += 1
                elif nums[i] + nums[p1] + nums[p2] > 0:
                    p2 -= 1
                else:
                    p1 += 1
        
        return result
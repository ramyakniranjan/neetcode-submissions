class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        nums.sort()
        n = len(nums) // 3

        res = []
        count = 0
        prev = None

        for i in range(len(nums)):
            if nums[i] == prev:
                count += 1
            else: 
                prev = nums[i]
                count = 1

            if count > n and prev not in res:
                res.append(nums[i])

        return res
                
                
        
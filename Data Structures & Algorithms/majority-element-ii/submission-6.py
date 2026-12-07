class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        copied_nums = set(nums.copy())
        res = []
        for num in copied_nums:
            if nums.count(num) > (len(nums)//3):
                res.append(num)
        return res
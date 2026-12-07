class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        copied_nums = set(nums.copy())

        res = []

        for num in copied_nums:
            if nums.count(num) > (len(nums)//3):
                res.append(num)
        
        return res






        # #  Boyer-Moore Voting Algorithm

        # candidate1 = None
        # candidate2 = None

        # count1 = 0
        # count2 = 0

        # # First pass: Find potential candidates

        # for num in nums:
        #     if num == candidate1:
        #         count1 += 1
            
        #     elif num == candidate2:
        #         count2 += 1

        #     elif count1 == 0:
        #         candidate1 = num
        #         count1 = 1

        #     elif count2 == 0:
        #         candidate2 = num
        #         count2 = 1
            
        #     else:
        #         count1 -= 1
        #         count2 -= 1

        # # Second pass: Verify candidates

        # res = []

        # if nums.count(candidate1) > len(nums) // 3:
        #     res.append(candidate1)
        
        # if candidate2 != candidate1:
        #     if nums.count(candidate2) > len(nums) // 3:
        #         res.append(candidate2)

        # return res



            

                
                
        
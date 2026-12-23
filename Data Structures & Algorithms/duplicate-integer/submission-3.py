class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checklist = {}

        for num in nums:
            if num not in checklist:
                checklist[num] = 1
            else:
                checklist[num] += 1
                return True
        
        return False
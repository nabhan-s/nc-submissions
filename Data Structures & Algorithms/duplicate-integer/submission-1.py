class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # while in array
        # map nums[i] to dict
        # if any dict key value > 1, return true
        # else: false


        myset = set()

        for num in nums:
            if num in myset:
                return True
            myset.add(num)
        return False
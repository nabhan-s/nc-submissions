class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #return len(set(nums)) == len(nums)

        checkset = set()

        for num in nums:
            if num in checkset:
                return True
            checkset.add(num)

        return False
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        checkhash = {}
        
        if len(s) != len(t):
            return False
        
        for letter in s:
            if letter not in checkhash:
                checkhash[letter] = 1
            else:
                checkhash[letter] += 1
        
        for letter in t:
            if letter in checkhash and checkhash[letter] > 0:
                checkhash[letter] -= 1
            else:
                return False
        
        return True
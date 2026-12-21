class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniq = []
        for elems in nums:
            if elems in uniq:
                return True
            uniq.append(elems)
        
        return False
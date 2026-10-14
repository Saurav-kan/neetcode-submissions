class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setItems = set()

        for i in nums:
            if i in setItems:
                return True
            else:
                setItems.add(i)
        return False
        
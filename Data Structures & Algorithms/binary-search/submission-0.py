class Solution:
    def search(self, nums: List[int], target: int) -> int:
        indexmax = len(nums)-1
        indexmin = 0

        while (indexmin <= indexmax):
            index = (int)(indexmin +(indexmax - indexmin)//2)
            if(nums[index]==target):
                return index
            elif(nums[index] > target):
                indexmax = index-1
            else:
                indexmin = index + 1


        return -1        
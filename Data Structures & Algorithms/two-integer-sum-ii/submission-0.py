class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashmap = dict()

        for i in range(len(numbers)):
            t = target - numbers[i]
            if(t in hashmap):
                return [hashmap[t], i+1]
            else:
                hashmap[numbers[i]] = i+1
        
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = dict()

        for num in nums:
            if(numbers.get(num) == None):
                numbers[num] = 1
            else:
                numbers[num] = numbers[num]+1
        
        ret =[]
        sortedDict = sorted(numbers.items(), key=lambda kv: kv[1], reverse=True)
        print(sortedDict)


        for i in range (k):
            ret.append(sortedDict[i][0])

        return ret

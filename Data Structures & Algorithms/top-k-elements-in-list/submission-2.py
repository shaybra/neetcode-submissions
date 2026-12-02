from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        thedic = defaultdict(int)
        for num in nums:
            thedic[num] = thedic[num] + 1
        
        theotherdic = defaultdict(list)
        for key, value in thedic.items():
            theotherdic[value].append(key)

        listtoreturn = list()
        for i in range(len(nums), 0, -1):
            if theotherdic[i]:
                listtoreturn.extend(theotherdic[i])

        return listtoreturn[:k]
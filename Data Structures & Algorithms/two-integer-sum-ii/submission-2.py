from bisect import bisect_left

class Solution:
    def findNumber(self, numbers: List[int], target: int) -> int:
        idx = bisect_left(numbers, target)
        found = idx < len(numbers) and numbers[idx] == target
        return idx if found else -1

    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i, number in enumerate(numbers):
            j = self.findNumber(numbers, target - number)
            if j != -1 and i != j:
                return sorted([i+1, j+1])

        return [-1, -1]
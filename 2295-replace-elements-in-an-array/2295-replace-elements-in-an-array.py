class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        map_ = {x:i for i,x in enumerate(nums)}
        for x, y in operations:
            index = map_[x]
            nums[index] = y
            map_.pop(x)
            map_[y] = index
        return nums

class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        subsets = 1<<n
        ans = set()

        for s in range(subsets):
            list_ = []
            for i in range(n):
                if s & (1<<i):
                    list_.append(nums[i])
            ans.add(tuple(list_))
        return [list(x) for x in ans]
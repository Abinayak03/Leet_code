class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        for a in arr:
           count[a] = count.get(a,0) + 1
        for key, value in count.items():
            if value == 1:
                k-=1
            if k==0:
                return key
        return "" 
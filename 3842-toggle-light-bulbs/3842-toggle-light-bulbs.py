class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        counts = {}

        for bulb in bulbs:
            counts[bulb] = counts.get(bulb, 0)+1
        for bulb, count in counts.items():
            if count%2!=0:
                ans.append(bulb)
        ans.sort()
        return ans



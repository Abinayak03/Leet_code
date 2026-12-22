class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = {}
        deletions = 0
        for c in s:
            count[c] = count.get(c, 0) + 1
        sorted_chars = sorted(count, key=lambda c: count[c])

        for c in sorted_chars:
            if len(count) <= k:
                break

            deletions += count[c]
            del count[c]

        return deletions

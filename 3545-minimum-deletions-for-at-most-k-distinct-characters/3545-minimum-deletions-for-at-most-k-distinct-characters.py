class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        '''d = defaultdict(int)
        for c in s:
            d[c] += 1
        
        return sum(sorted(d.values(), reverse=True)[k:])'''
        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1
        sorted_chars = sorted(count.values(), reverse = True)

        return sum(sorted_chars[k:]) if len(count)>k else 0
        '''count = {}
        deletions = 0
        for c in s:
            count[c] = count.get(c, 0) + 1
        sorted_chars = sorted(count, key=lambda c: count[c])

        for c in sorted_chars:
            if len(count) <= k:
                break

            deletions += count[c]
            del count[c]

        return deletions'''

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        '''word = "".join(words)
        size = len(s)
        if word[:size] == s:
            return True
        return False'''
        # fails here s = "a"  words = ["aa","aaaa","banana"]

        word = ""
        for w in words:
            word+=w
            if word == s:
                return True
        return False
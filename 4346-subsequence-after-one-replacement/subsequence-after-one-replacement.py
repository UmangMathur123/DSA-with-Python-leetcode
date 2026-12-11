class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        
        if m > n:
            return False
            
        # pref[i] stores the earliest index in t where s[0..i] finishes matching
        pref = [n] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j < n:
                pref[i] = j
                j += 1
            else:
                break
                
        # If s is already a subsequence of t without any replacements
        if pref[m - 1] < n:
            return True
            
        # suff[i] stores the latest index in t where s[i..m-1] starts matching
        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break
                
        # Try replacing s[i] for each index i from 0 to m - 1
        for i in range(m):
            left_bound = pref[i - 1] if i > 0 else -1
            right_bound = suff[i + 1] if i + 1 < m else n
            
            # We need at least one character in t strictly between left_bound and right_bound
            if left_bound < n and right_bound > -1 and left_bound + 1 < right_bound:
                return True
                
        return False

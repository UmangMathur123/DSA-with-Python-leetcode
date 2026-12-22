from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each distinct character
        counts = sorted(Counter(s).values())
        
        # If distinct characters are already <= k, no deletions needed
        if len(counts) <= k:
            return 0
            
        # Delete all occurrences of the (len(counts) - k) least frequent characters
        return sum(counts[:len(counts) - k])

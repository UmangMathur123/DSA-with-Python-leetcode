class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        # Track indices where we place buckets, or mutate a list
        arr = list(hamsters)
        
        for i in range(n):
            if arr[i] == 'H':
                # 1. Check if already fed by a bucket on the left
                if i > 0 and arr[i - 1] == 'B':
                    continue
                
                # 2. Greedily try to place a bucket on the right
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1
                # 3. Otherwise, try to place a bucket on the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1
                # 4. Neither side is available
                else:
                    return -1
                    
        return buckets

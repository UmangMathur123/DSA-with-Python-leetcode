class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        store = []
        i = 0

        while i < n:
            c = 0
            j = 0
            
            while j < n:
                if arr[i] == arr[j]:
                    c = c + 1
                j = j + 1
                
            if c == 1:
                store.append(arr[i])
                
            i = i + 1

        if len(store) >= k:
            return store[k - 1]
        else:
            return ""

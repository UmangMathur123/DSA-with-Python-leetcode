class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # n = len(arr)          # Line 1
        # store = []            # Line 2
        # i = 0                 # Line 3

        # while i < n:          # Line 4
        #     c = 0             # Line 5
        #     j = 0             # Line 6
            
        #     while j < n:      # Line 7
        #         if arr[i] == arr[j]:  # Line 8
        #             c = c + 1         # Line 9
        #         j = j + 1             # Line 10
                
        #     if c == 1:                # Line 11
        #         store.append(arr[i])  # Line 12
                
        #     i = i + 1                 # Line 13

        # if len(store) >= k:           # Line 14
        #     return store[k - 1]       # Line 15
        # else:                         # Line 16
        #     return ""                -



        for i in arr:
            if arr.count(i)==1:
                k=k-1
                if k==0:
                    return i
        return ""
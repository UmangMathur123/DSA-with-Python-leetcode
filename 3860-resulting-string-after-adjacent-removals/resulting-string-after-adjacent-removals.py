class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        
        for ch in s:
            if stack:
                # ASCII वैल्यू का अंतर निकालें
                diff = abs(ord(stack[-1]) - ord(ch))
                
                # अगर अक्षर लगातार हैं (diff == 1) या 'a' और 'z' हैं (diff == 25)
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            
            stack.append(ch)
            
        return "".join(stack)
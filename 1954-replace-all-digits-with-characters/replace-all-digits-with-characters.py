class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        
        for i in range(1, len(chars), 2):
            # Pichhle character ki ASCII value mein current digit add karke naya character banayein
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
            
        return "".join(chars)
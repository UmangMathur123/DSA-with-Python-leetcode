class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Agar koi button press nahi hua, to sirf initial state rahegi
        if presses == 0:
            return 1
        
        # Agar sirf 1 bulb hai (ON ya OFF)
        if n == 1:
            return 2
        
        # Agar 2 bulbs hain
        if n == 2:
            return 3 if presses == 1 else 4
        
        # Agar 3 ya usse zyada bulbs hain
        if presses == 1:
            return 4
        elif presses == 2:
            return 7
        else:
            return 8
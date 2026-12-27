class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = dict()
        t_dict = dict()

        for char in s:
            if char in s_dict:
                s_dict[char] += 1 #update the value 
            else:
                s_dict[char] = 1 #first time seeing the char
        
        for char in t:
            if char in t_dict:
                t_dict[char] += 1 #update the value 
            else:
                t_dict[char] = 1 #first time seeing the char
    
        return s_dict == t_dict
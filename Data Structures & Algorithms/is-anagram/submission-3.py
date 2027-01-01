class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #dictionarys with keys as each letter, values are the frequency
        #loop through the strings, if the dictionaries are equal, return true (otherwise false)

        s_dict = dict() 
        t_dict = dict()

        for i in s: #loop through string s and populate the dictionary accordingly
            if i in s_dict:
                s_dict[i] += 1
            else:
                s_dict[i] = 1
        
        for j in t: #loop through string t and populate the dictionary accordingly
            if j in t_dict:
                t_dict[j] += 1
            else:
                t_dict[j] = 1
        
        # print(s_dict)
        # print(t_dict)
        return s_dict == t_dict


        
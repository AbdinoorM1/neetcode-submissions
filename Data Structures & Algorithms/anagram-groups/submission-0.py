class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()
        for i in range(len(strs)):
            sort = str(sorted(strs[i]))
            if sort in d:
                d[sort].append(strs[i])

            else:
                d[sort] = [strs[i]]
        grouped = list(d.values())
        return grouped


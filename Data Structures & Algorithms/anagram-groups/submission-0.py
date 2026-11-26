class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)

        for item in strs:
            count = [0] * 26  #this is key which maps each letter count
            for char in item:
                count[ord(char) - ord("a")] += 1 #index for letter and + 1
            ans[tuple(count)].append(item)
        
        return list(ans.values())

    
            
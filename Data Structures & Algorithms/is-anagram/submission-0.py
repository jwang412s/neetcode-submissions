class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}

        for i,n in enumerate(s):
            hashmap1[n] = hashmap1.get(n, 0) + 1

        for i,n in enumerate(t):
            hashmap2[n] = hashmap2.get(n, 0) + 1

        if hashmap1 == hashmap2:
            return True
        else:
            return False


        
        
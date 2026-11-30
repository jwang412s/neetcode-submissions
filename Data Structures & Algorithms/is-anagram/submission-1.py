class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}
        ans = False

        for index, letter in enumerate(s):
            hashmap1[letter] = hashmap1.get(letter, 0) + 1
        
        for index, letter in enumerate(t):
            hashmap2[letter] = hashmap2.get(letter, 0) + 1

        if hashmap1 == hashmap2:
            return True
        else:
            return False
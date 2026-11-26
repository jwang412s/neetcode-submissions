class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        result = 0

        for right in range(len(s)):
            curr = s[right]
            count[curr] = count.get(curr, 0) + 1
            max_freq = max(max_freq, count[curr])

            windowsize = right - left + 1
            windowreq = windowsize - max_freq

            if windowreq > k:
                count[s[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
        return result
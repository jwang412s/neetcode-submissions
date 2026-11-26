class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_freq = 0
        result = 0

        for right in range(len(s)):
            current = s[right]
            count[current] = count.get(current, 0) + 1

            max_freq = max(max_freq, count[current])

            window_len = right - left + 1
            req_replacements = window_len - max_freq

            if req_replacements > k:
                count[s[left]] -= 1
                left +=1

            result = max(result, right - left + 1)
        return result
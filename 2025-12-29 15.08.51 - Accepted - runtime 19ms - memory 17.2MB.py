class Solution:
    def stringHash(self, s: str, k: int) -> str:
        result = []
        n = len(s)
        
        for i in range(0, n, k):
            substring = s[i:i+k]
            hash_sum = sum(ord(c) - ord('a') for c in substring)
            hashed_char = chr(ord('a') + hash_sum % 26)
            result.append(hashed_char)
        
        return ''.join(result)
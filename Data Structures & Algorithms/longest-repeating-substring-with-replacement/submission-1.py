class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_table = {} # at most length of 26
        max_freq = 0
        window_size = 0
        max_window = 0
        left = 0
        
        def get_max_freq():
            maxx = 0 
            for char in freq_table:
                maxx = max(maxx, freq_table[char])
            return maxx

        # initializing the freq of each upper case character
        for i in range(65, 91):
            freq_table[chr(i)] = 0

        for right in range(len(s)):

            freq_table[s[right]] += 1
            window_size += 1
            max_freq = get_max_freq()
            
            while window_size - max_freq > k:
                freq_table[s[left]] -= 1
                max_freq = get_max_freq()
                window_size -= 1
                left += 1
            
            max_window = max(max_window, right - left + 1)

        return max_window

        




from typing import List
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Initialize a default dictionary to hold lists of anagrams
        freq = defaultdict(list)
        
        for word in strs:
            # Initialize a list of 26 zeros for character frequency
            char_count = [0] * 26
            for c in word:
                # Increment the count for this character
                char_count[ord(c) - ord('a')] += 1
            # Convert the list to a tuple to use as a dictionary key
            key = tuple(char_count)
            freq[key].append(word)
        
        # Return the grouped anagrams as a list of lists
        return list(freq.values())

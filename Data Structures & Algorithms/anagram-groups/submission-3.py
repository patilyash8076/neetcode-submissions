from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Sort strs by sorted characters so all matching anagrams are adjacent
        strs.sort(key=lambda s: "".join(sorted(s)))
        
        res = []
        arr = [strs[0]]  # Start the first group with the first word
        left = 0
        right = 1
        
        # Single loop checking right against the end of the list
        while right < len(strs):
            if "".join(sorted(strs[left])) == "".join(sorted(strs[right])):
                arr.append(strs[right])
                right += 1
            else:
                res.append(arr)       # Save the finished group
                arr = [strs[right]]   # Start a brand new group
                left = right          # Move left to the start of the new group
                right += 1
                
        res.append(arr)  # Append the very last group after the loop finishes
        return res
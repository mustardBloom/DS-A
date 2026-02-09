"""
https://leetcode.com/problems/longest-substring-without-repeating-characters/description/?envType=company&envId=walmart-labs&favoriteSlug=walmart-labs-three-months
Given a string s, find the length of the longest substring without duplicate characters.

 

Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
 

Constraints:

0 <= s.length <= 5 * 104
s consists of English letters, digits, symbols and spaces.
 
"""

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # j = 0
        # maxlen = 0
        # chars = {}
        # for i, c in enumerate (list(s)):
        #     print(j, i, maxlen, c)
        #     if c in chars and chars[c] >= j:
        #         j = chars[c]+1
        #     chars[c] = i
        #     if(maxlen < i-j+1):
        #         maxlen = i-j+1
        # return maxlen


        # if(len(s) <= 1): return len(s)

        seen = {}  # char -> most recent index
        # seen = [-1] * 1000
        left = 0
        max_len = 0
        
        for right, char in enumerate(s):
            #char = ord(char)
            # print(ord(char))
            # If char was seen AND is within current window
            #if seen[char] != -1 and seen[char] >= left:
            if char in seen and seen[char] >= left: ###!!for this condiction, we need an edge case when the char is seen but not in the current window
                # Move left pointer past the duplicate
                left = seen[char] + 1
            
            # Update the most recent position of this char
            seen[char] = right
            
            # Update max length
            max_len = max(max_len, right - left + 1)
        
        return max_len

s = "abcabcbb"
print(Solution().lengthOfLongestSubstring(s))
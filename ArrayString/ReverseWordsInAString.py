"""
https://leetcode.com/problems/reverse-words-in-a-string/description/?envType=study-plan-v2&envId=leetcode-75

151. Reverse Words in a String
Given an input string s, reverse the order of the words.

A word is defined as a sequence of non-space characters. The words in s will be separated by at least one space.

Return a string of the words in reverse order concatenated by a single space.

Note that s may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.

 

Example 1:

Input: s = "the sky is blue"
Output: "blue is sky the"
Example 2:

Input: s = "  hello world  "
Output: "world hello"
Explanation: Your reversed string should not contain leading or trailing spaces.
Example 3:

Input: s = "a good   example"
Output: "example good a"
Explanation: You need to reduce multiple spaces between two words to a single space in the reversed string.
"""

class Solution:
#     def reverseWords(self, s: str) -> str:
#         return " ".join(reversed(s.split()))
    
        def reverseWords2(self, s: str) -> str:
            return " ".join(s.split()[::-1])  # Slice with [::-1]
     
s = Solution()
print(s.reverseWords2("the sky is blue"))



"""
# Method 1: Slice with [::-1]
words = s.split()
words[::-1]  # Same as reversed()

# Method 2: Use sorted() with reverse=True (for sorting)
sorted([3,1,2], reverse=True)  # [3,2,1]

# Method 3: list.reverse() - modifies in place
words = [1, 2, 3]
words.reverse()  # words is now [3, 2, 1]
##############################################################################################################
s.split() will by default split by whitespace and ignore multiple spaces, leading and trailing spaces.
" ".join() will join the list of words with a single space in between, ensuring that there are no extra spaces in the final output.
" ".join(s.split()) will effectively trim the string and reduce multiple spaces to a single space, while also splitting it into words. 
##########################################################################################
s = "the sky is blue"
s.split()
# result: ['the', 'sky', 'is', 'blue']

words = ['the', 'sky', 'is', 'blue']
print(reversed(words))
#<list_reverseiterator object at 0x10df4e1d0>

list(reversed(words))
# result: ['blue', 'is', 'sky', 'the']

" ".join(list(reversed(words)))      # use space as glue to join the reversed list of words
# result: "blue is sky the"

"-".join(words)      # use hyphen as glue to join the list of words
# result: "blue-is-sky-the"

"❤️".join(words)     # use heart emoji as glue to join the list of words
# result: "blue❤️is❤️sky❤️the"
##############################################################################################
🔥 Most Important Built-in Functions
1. List/Sequence Operations
Function        What it does        Example
len()           Get length          len([1,2,3]) → 3
sorted()        Return sorted list  sorted([3,1,2]) → [1,2,3]
reversed()      Reverse iterator    list(reversed([1,2,3])) → [3,2,1]
sum()           Add all elements    sum([1,2,3]) → 6
min()           Find minimum        min([3,1,2]) → 1
max()           Find maximum        max([3,1,2]) → 3
abs()           Absolute value      abs(-5) → 5     
2. Iteration Helpers
Function        What it does        Example
range()         Generate numbers    list(range(3)) → [0,1,2]
enumerate()     Index + value       list(enumerate(['a','b'])) → [(0,'a'),(1,'b')] 
zip()           Pair elements       list(zip([1,2],['a','b'])) → [(1,'a'),(2,'b')]
# map()           Apply function to all list(map(str, [1,2,3])) → ['1','2','3']
# filter()        Keep matching items list(filter(lambda x: x>1, [1,2,3])) → [2,3]
3. Type Conversion
Function        What it does        Example
int()           Convert to integer  int("42") → 42
str()           Convert to string   str(42) → "42"
list()          Convert to list     list("abc") → ['a','b','c']
set()           Convert to set      set([1,1,2]) → {1,2}
# tuple()         Convert to tuple    tuple([1,2]) → (1,2)
# dict()          Convert to dict     dict([('a',1)]) → {'a':1}
# bool()          Convert to boolean  bool(0) → False
# float()         Convert to float    float("3.14") → 3.14
4. String/Character Operations
Function        What it does        Example
ord()           Char → ASCII number ord('a') → 97
chr()           ASCII number → Char chr(97) → 'a'
# 5. Logic & Checking
# Function        What it does        Example
# all()           All True?           all([True, True, False]) → False
# any()           Any True?           any([False, False, True]) → True
# isinstance()    Check type          isinstance(5, int) → True
# 6. Other Useful Ones
# Function        What it does        Example
# pow()           Power               pow(2, 3) → 8
# round()         Round number        round(3.7) → 4
# divmod()        Quotient & remainder divmod(7, 3) → (2, 1)
# bin()           To binary string    bin(5) → '0b101'
# hex()           To hex string       hex(255) → '0xff'
###################################################################################
list() 可以把任何可迭代对象 (iterable) 转成列表：
# string → list
list("abc")        # ['a', 'b', 'c']

# range → list
list(range(3))     # [0, 1, 2]

# set → list
list({1, 2, 3})    # [1, 2, 3]

# reversed → list
list(reversed([1,2,3]))  # [3, 2, 1]
##################################################################################
divmod(a, b) 一次性返回 商 (quotient) 和 余数 (remainder)：
divmod(7, 3)
# 结果: (2, 1)
# 因为: 7 ÷ 3 = 2 余 1
#等价于: (7 // 3, 7 % 3)  # (2, 1)
# 例：125秒转成分钟和秒
minutes, seconds = divmod(125, 60)
# minutes = 2, seconds = 5
#####################################################################
 ✅ join() 可以接受任何可迭代对象 (iterable)，不一定是 list。

# reversed() 返回的是 iterator，不是 list
" ".join(reversed(s.split()))  # ✅ 直接可以用！

可以 join 的类型：
类型        例子                        结果
list        " ".join(['a','b'])     "a b"
tuple       " ".join(('a','b'))     "a b"
set         " ".join({'a','b'})     "a b" (顺序不定)
reversed    " ".join(reversed(['a','b']))  "b a"
generator   " ".join(x for x in ['a','b'])  "a b"

 唯一要求：里面的元素必须是字符串
python" ".join([1, 2, 3])  # ❌ 报错！数字不行
" ".join(map(str, [1, 2, 3]))  # ✅ 先转成字符串
# 结果: "1 2 3"

join() 不挑食，只要是 iterable 就能吃 🍽️
但里面的元素必须是 字符串 🔤
##########################################################################################
其他常用切片
切片            含义            例子(s = "hello")
[::1]           正常顺序        "hello"
[::-1]          反转            "olleh"
[::2]           每隔1个取       "hlo"
[::-2]          反转后每隔1个取  "olh"
[1:4]           取索引1到3      "ell"
[:-1]           去掉最后一个    "hell"
[1:]            去掉第一个      "ello"

# 判断回文 (Palindrome)
s == s[::-1]

# 反转单词顺序
" ".join(s.split()[::-1])

# 反转列表（不用 reversed()）
nums[::-1]
"""

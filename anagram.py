def is_anagram(str1, str2):
    return sorted(str1) == sorted(str2)

# Example usage
print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))

#using counter
from collections import Counter

def is_anagram(str1, str2):
    return Counter(str1) == Counter(str2)

# Example usage
print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
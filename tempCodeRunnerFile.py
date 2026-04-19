import re
def anagram(kata1, kata2):
    k1 = sorted(re.sub(r'[^a-z]', '', kata1.lower()))
    k2 = sorted(re.sub(r'[^a-z]', '', kata2.lower()))
    return k1 == k2

print(anagram("mata", "atma"))
print(anagram("mata", "makan"))
# 242. Valid Anagram

s = "anagram"
t = "nagaram"

def vaidanagram(s,t):
    if len(s) != len(t):
        return False
    return sorted(s) == sorted(t)

print(vaidanagram(s,t))
    
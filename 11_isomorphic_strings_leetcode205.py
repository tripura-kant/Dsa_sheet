# Isomorphic Strings - https://leetcode.com/problems/isomorphic-strings/


s = "egg"
t = "add"

hash_map = {}

for i in range(0, len(s)):
    if s[i] in hash_map:
        hash_map[s[i]] += 1
    else:
        hash_map[s[i]] = 1

for j in range(0, len(t)):
    if t[j] in hash_map and t[j] 

print(hash_map)

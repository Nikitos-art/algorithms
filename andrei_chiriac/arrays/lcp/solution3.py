def longestCommonPrefix(strs: list[str]) -> str:
    res = ""
    for w1, w2, w3, w4 in zip(*strs):
        for num in range(len(w1)):
            if w1[num] == w2[num] == w3[num] == w4[num]:
                res += w1[num]
    return res
    

                

print(longestCommonPrefix(["flower","flow", "flood", "flight"]))
"""
Input: strs = ["flower",
                "flow",
                "flood",
                "flight"]
Output: "fl"
"""
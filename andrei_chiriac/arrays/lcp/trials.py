def longestCommonPrefix(strs: list[str]) -> str:

    res = ""
    min_length = len(strs[0])
    
    for item in strs:
        if len(item) < min_length:
            min_length = len(item)

    magic = len(strs)-1

    for j in range(len(strs[:magic])):    
        for i in range(min_length):
            if strs[j][i] == strs[j+1][i]:
                if strs[j][i]:
                    res += strs[j][i]


    print("***** result****", res)
                

longestCommonPrefix(["flower","flow", "flood", "flight"])
"""
Input: strs = ["flower",
                "flow",
                "flood",
                "flight"]
Output: "fl"
"""
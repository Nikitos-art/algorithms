from andrei_chiriac.lcp.lcp import lcp


def longestCommonPrefix(strs: list[str]) -> str:
    func = lcp(strs[0], strs[1])
    for i in range(2, len(strs)):
        func =  lcp(func, strs[i])
    return func
                

print(longestCommonPrefix(["flower","flow", "flood", "flight"]))
"""
Input: strs = ["flower",
                "flow",
                "flood",
                "flight"]
Output: "fl"
"""
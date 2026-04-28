def longestCommonPrefix(strs: list[str]) -> str:
    res = ""

    mappings = []

    for word in strs:
        map_obj = {}
        for index, letter in enumerate(word):
            map_obj[letter] = index
        mappings.append(map_obj)
    
    dict_sets = [set(d.items()) for d in mappings]
    common_key_value_pairs = set.intersection(*dict_sets)
    sorted_list = sorted(list(common_key_value_pairs), key=lambda x: x[1])
    result_string = "".join(char for char, index in sorted_list)
    return result_string
    

                

print(longestCommonPrefix(["flower","flow", "flood", "flight"]))
"""
Input: strs = ["flower",
                "flow",
                "flood",
                "flight"]
Output: "fl"
"""
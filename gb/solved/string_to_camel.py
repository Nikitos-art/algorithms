"""
Завершите метод, чтобы он преобразовывал слова, разделенные тире/подчеркиванием, в верблюжий регистр.
Первое слово в выводе должно быть написано с заглавной буквы только в том случае, если исходное слово
было написано с заглавной буквы (известный как верхний верблюжий регистр, также часто называемый регистром Паскаля).

Требуемый результат

"the-stealth-warrior" gets converted to "theStealthWarrior"
"The_Stealth_Warrior" gets converted to "TheStealthWarrior"

"""

# print(to_camel_case("The_Stealth_Warrior"))
# print(to_camel_case("the-stealth-warrior"))

########################## Solution 1 (My solution) #################################
# def dash_to_camel(string):
#     CamStr = ""
#     CamStr += string[0]
#     for cur_elem in string[1:]:
#         pre_elem = string[string.index(cur_elem)-1]
#         if pre_elem == "-" or pre_elem == "_":
#             CamStr += cur_elem.upper()
#         elif cur_elem == "-" or cur_elem == "_":
#             pass
#         else:
#             CamStr += cur_elem
#
#     return CamStr
########################### Solution 2 #################################
# def to_camel_case(text):
#     cap = False
#     newText = ''
#     for t in text:
#         if t == '_' or t == '-':
#             cap = True
#             continue
#         else:
#             if cap == True:
#                 t = t.upper()
#             newText = newText + t
#             cap = False
#     return newText
############################# SOLUTION 3 #########################
# def to_camel_case(text):
#     return text[:1] + text.title()[1:].replace('_', '').replace('-', '')

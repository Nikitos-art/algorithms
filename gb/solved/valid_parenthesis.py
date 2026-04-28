"""
Напишите функцию, которая принимает строку скобок и определяет, допустим ли порядок скобок.
Функция должна возвращать true, если строка допустима, и false, если она недействительна.

Требуемый результат

"()"              =>  true
")(()))"          =>  false
"("               =>  false
"(())((()())())"  =>  true
"""


"""
Решение по шаблону

def valid_parentheses(string):
    cnt = 0
    for char in string:
        if char == '(': cnt += 1
        if char == ')': cnt -= 1
        if cnt < 0: return False
    return True if cnt == 0 else False



Решение one line

valid_parentheses=lambda s:(not s) or s.count('(')==s.count(')')and s.rfind('(')<s.rfind(')')



Метод str.rfind() возвращает индекс последнего совпадения подстроки sub в строке str, где подстрока или символ sub находится в пределах среза str[start:end]. Другими словами, находит и возвращает индекс по которому обнаруживается конец указанной подстроки в исходной строке str.
"""
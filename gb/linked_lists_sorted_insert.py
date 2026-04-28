"""
Напишите функцию SortedInsert(), которая вставляет узел в правильное место предварительно отсортированного
связанного списка, отсортированного в порядке возрастания.
SortedInsert принимает заголовок связанного списка и данные, используемые для создания узла,
в качестве аргументов. SortedInsert() также должен возвращать заголовок списка.

Требуемый результат

sortedInsert(1 -> 2 -> 3 -> null, 4) === 1 -> 2 -> 3 -> 4 -> null)
sortedInsert(1 -> 7 -> 8 -> null, 5) === 1 -> 5 -> 7 -> 8 -> null)
sortedInsert(3 -> 5 -> 9 -> null, 7) === 3 -> 5 -> 7 -> 9 -> null)
"""


class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None

def sorted_insert(head, data):
    if head is None or head.data > data:
        n = Node(data)
        n.next = head
        return n
    head.next = sorted_insert(head.next, data)
    return head


sorted_insert("1 -> 2 -> 3 -> null, 4")


"""
Решение c class

class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = Non

def sorted_insert(head, data):
    if head is None or head.data > data:
        n = Node(data)
        n.next = head
        return n
    head.next = sorted_insert(head.next, data)
    return head



Python позволяет определять собственные типы с помощью классов. class представляет некоторую сущность. 
Конкретным воплощением класса является объект.

"""

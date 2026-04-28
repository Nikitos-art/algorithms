"""
Числа Фибоначчи — это числа в следующей целочисленной последовательности (Fn):
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, ...
такие как
F(n) = F(n-1) + F(n-2), где F(0) = 0 и F(1) = 1.
Имея число, скажем, prod (для произведения), мы ищем два числа Фибоначчи F(n) и F(n+1), проверяя
F(n) * F(n+1) = произведение.
Ваша функция productFib принимает целое число (prod) и возвращает массив:
[F(n), F(n+1), True]; если F(n) * F(n+1) = prod.
Если вы не найдете два последовательных F(n), подтверждающих F(n) * F(n+1) = prod, вы вернете
[F(n), F(n+1), False];
F(n) — наименьший, такой как F(n) * F(n+1) > prod.
"""


# fib_nums = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]

def fib_nums(fib_1, fib_2):
    fib_1, fib_2 = fib_2, fib_2 + fib_1
    return fib_1, fib_2


print(fib_nums(1, 2))
print(fib_nums())


# def productFib(prod):
#     for ind, fib in enumerate(fib_nums):
#         current_product = fib_nums[ind] * fib_nums[ind + 1]
#         if current_product == prod:
#             return [f"F({fib_nums[ind]}), F({fib_nums[ind+1]})", True]
#         elif fib_nums[ind] * fib_nums[ind + 1] < prod < fib_nums[ind + 1] * fib_nums[ind + 2]:
#             return [f"F({fib_nums[ind+1]}), F({fib_nums[ind+2]})", False]
#         else:
#             pass


# print(productFib(714))

"""
productFib(714) # should return (21, 34, true),
                # since F(8) = 21, F(9) = 34 and 714 = 21 * 34

productFib(800) # should return (34, 55, false),
                # since F(8) = 21, F(9) = 34, F(10) = 55 and 21 * 34 < 800 < 34 * 55
-----
productFib(714) # should return [21, 34, true],
productFib(800) # should return [34, 55, false],
"""

"""
Решение c несколькими функциями

memoize = {0:0,1:1}

def fibonacci(n):
    if n not in memoize:
        memoize[n] = fibonacci(n - 1) + fibonacci(n - 2)
    return memoize[n]

def productFib(prod):
    n = 2
    while prod > fibonacci(n) * fibonacci(n+1):
        n += 1
    if prod == fibonacci(n) * fibonacci(n+1):
        return [fibonacci(n), fibonacci(n+1), True]
    return [fibonacci(n), fibonacci(n+1), False]



Решение c list comprehension

def productFib(prod):
  a, b = 0, 1
  while prod > a * b:
    a, b = b, a + b
  return [a, b, prod == a * b]



==	равно
"""

####################### MY FIRST SOLUTION ######################################
# def productFib(prod):
#     for ind, fib in enumerate(fib_nums):
#         current_product = fib_nums[ind] * fib_nums[ind + 1]
#         if current_product == prod:
#             return [f"F({fib_nums[ind]}), F({fib_nums[ind+1]})", True]
#         elif fib_nums[ind] * fib_nums[ind + 1] < prod < fib_nums[ind + 1] * fib_nums[ind + 2]:
#             return [f"F({fib_nums[ind+1]}), F({fib_nums[ind+2]})", False]
#         else:
#             pass

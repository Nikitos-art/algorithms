from itertools import product

def reg_sum_hits(number_of_dice, number_of_sides):
    dice_sides = [i for i in range(1, number_of_sides+1)]
    possible_outcomes = list(product(dice_sides, repeat=number_of_dice))
    hits = {}
    for outcome in possible_outcomes:
        total_sum = sum(outcome)
        if total_sum not in hits:
            hits[total_sum] = []
        hits[total_sum].append(outcome)
    result = []
    for key in hits.keys():
        result.append([key, len(hits[key])])
    return result


print(reg_sum_hits(3, 4))
import itertools


def rolldice_sum_prob(sum_, dice_amount):
    variations = []
    dice_product = 6 ** dice_amount
    if sum_ > dice_amount * 6:
        return 0
    else:
        for combination in itertools.product(range(1, 7), repeat=dice_amount):
            if sum(combination) == sum_:
                variations.append(list(combination))
    prob = len(variations) / dice_product
    return prob

print(rolldice_sum_prob(8, 4))
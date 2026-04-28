#print(prices.index(cur_price))

def maxProfit(prices):
    final_max = 0
    cur_highest = 0
    for cur_price in prices:
        for i in range(len(prices[:prices.index(cur_price)])):
            cur_dif = (prices[i] * -1) + cur_price
            if cur_dif > cur_highest:
                cur_highest = cur_dif

    final_max = cur_highest
    return final_max

#input = [7, 1, 5, 3, 6, 4]
# output = 5
input = [7, 6, 4, 3, 1]
print(maxProfit(input))
# input = [7, 6, 4, 3, 1]
# output 0
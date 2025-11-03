#So if the stock cost $500 at 10:30am, that means stock_prices[60] = 500.

# Write an efficient function that takes stock_prices and returns the best profit I could have made from one purchase and one sale of one share of Apple stock yesterday.

def get_max_profit(stock_prices):
    # We need at least 2 prices to make a buy and sell
    if len(stock_prices) < 2:
        raise ValueError("Need at least two prices")
    
    # Track the lowest price seen so far (initially the first price)
    min_price = stock_prices[0]
    
    # Track the maximum profit possible (initially the profit from first to second price)
    max_profit = stock_prices[1] - stock_prices[0]
    
    # Start loop from index 1 because we already used index 0 as min_price
    for i in range(1, len(stock_prices)):
        current_price = stock_prices[i]
        
        # Calculate profit if we sell at current price after buying at min_price
        potential_profit = current_price - min_price
        
        # Update max_profit if this is better
        max_profit = max(max_profit, potential_profit)
        
        # Update min_price if current price is lower (possible better buy point)
        min_price = min(min_price, current_price)
    
    return max_profit


# Example usage:
# stock_prices = [10, 7, 5, 8, 11, 9]
# min_price starts at 10
# At 5 → min_price becomes 5, potential profit = 5-5=0
# At 11 → profit = 11-5=6 → max_profit becomes 6
# Final answer: 6
'''
Traveling Shopper
Given an amount of money you have, and an array of items you want to buy, determine how many of them you can afford.

The given amount will be in the format ["Amount", "Currency Code"]. For example: ["150.00", "USD"] or ["6000", "JPY"].
Each array item you want to purchase will be in the same format.
Use the following exchange rates to convert values:

Currency	1 Unit Equals
USD	1.00 USD
EUR	1.10 USD
GBP	1.25 USD
JPY	0.0070 USD
CAD	0.75 USD
If you can afford all the items in the list, return "Buy them all!".
Otherwise, return "Buy the first X items.", where X is the number of items you can afford when purchased in the order given.

'''

def buy_items(funds, items):
    # Define exchange rates
    exchange_rates = {
        "USD": 1.00,
        "EUR": 1.10,
        "GBP": 1.25,
        "JPY": 0.0070,
        "CAD": 0.75
    }

    # Convert funds to USD
    fund_amount = float(funds[0])
    fund_currency = funds[1]
    total_funds_in_usd = fund_amount * exchange_rates[fund_currency]

    # Calculate total cost of items
    total_cost = 0
    for item in items:
        item_amount = float(item[0])
        item_currency = item[1]
        total_cost += item_amount * exchange_rates[item_currency]

    # Determine if all items can be bought
    if total_funds_in_usd >= total_cost:
        return "Buy them all!"
    else:
        # Count how many items can be bought
        count = 0
        current_funds = total_funds_in_usd
        for item in items:
            item_amount = float(item[0])
            item_currency = item[1]
            item_cost = item_amount * exchange_rates[item_currency]
            if current_funds >= item_cost:
                count += 1
                current_funds -= item_cost
            else:
                break

        return f"Buy the first {count} items."
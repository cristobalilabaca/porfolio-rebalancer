# Portfolio Rebalancer

This is a portfolio representation in a Python class. It assumes that a Stock class has been defined, which has a symbol attribute and a “Price” method that takes a date and returns its price (a placeholder Stock class is included). The Portfolio class has the following methods:

constructor: Initializes the portfolio with a list of stocks allocations (stock distribution aim) and a empty list of stocks.
add_stock: Adds a stock to the portfolio. It takes a Stock object and the number of shares of that stock.
rebalance: Calculates the rebalancing adjustments needed for each stock in order to reach the target distribution, and returns a dictionary with the stock symbol as the key and the quantity of shares to buy or sell as the value.

Assumptions:
- The portfolio allocation must sum 100%.
- A portfolio can have fractions of a stock.
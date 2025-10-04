from decimal import Decimal
from typing import Any


class Stock:
    """Represents a stock with symbol and price functionality."""

    def __init__(self, symbol: str) -> None:
        """Initialize a stock with the given symbol.
        
        Args:
            symbol: The stock symbol (e.g., 'AAPL', 'GOOGL')
        """
        self.symbol = symbol

    def current_price(self) -> Decimal:
        """Get the current price of the stock.
        
        Returns:
            The current price as a Decimal
            
        Note:
            This is a placeholder implementation and currently does nothing.
        """
        pass


class Portfolio:
    """Manages a portfolio of stocks with target allocations."""

    def __init__(self, allocations: list[tuple[Stock, Decimal]]) -> None:
        """Initialize portfolio with target allocations.
        
        Args:
            allocations: List of (Stock, allocation_percentage) tuples
            
        Raises:
            ValueError: If allocations don't sum to 1.0
        """
        self._validate_allocations(allocations)
        self.allocations = allocations
        self.stocks: dict[str, dict[str, Any]] = {}

    def add_stock(self, stock: Stock, quantity: Decimal | int) -> None:
        """Add shares of a stock to the portfolio.
        
        Args:
            stock: The stock to add
            quantity: Number of shares to add (can be negative to remove)
        """
        if stock.symbol in self.stocks:
            self.stocks[stock.symbol]["quantity"] += quantity
        else:
            self.stocks[stock.symbol] = {"stock": stock, "quantity": quantity}

    def rebalance(self) -> dict[str, Decimal]:
        """Calculate the rebalancing adjustments needed for each stock.
        
        Returns:
            Dictionary mapping stock symbols to quantity adjustments needed
        """
        total_portfolio_value = self._calculate_total_value()
        stocks_adjustments = {}

        for stock, expected_distribution in self.allocations:
            expected_stock_balance = expected_distribution * total_portfolio_value
            expected_stock_amount = expected_stock_balance / stock.current_price()
            current_quantity = self.stocks[stock.symbol]["quantity"]

            stocks_adjustments[stock.symbol] = expected_stock_amount - current_quantity

        return stocks_adjustments

    def _validate_allocations(self, allocations: list[tuple[Stock, Decimal]]) -> None:
        """Validate that allocations sum to 1.0.
        
        Args:
            allocations: List of allocation tuples
            
        Raises:
            ValueError: If allocations don't sum to 1.0
        """
        allocations_total = sum(allocation[1] for allocation in allocations)
        if allocations_total != Decimal("1.0"):
            raise ValueError("Allocations must sum to 1.0")

    def _calculate_total_value(self) -> Decimal:
        """Calculate the total value of the portfolio.
        
        Returns:
            Total portfolio value as Decimal
        """
        total = Decimal("0")
        for stock_data in self.stocks.values():
            total += Decimal(str(stock_data["quantity"])) * stock_data["stock"].current_price()
        return total


# Example usage
if __name__ == "__main__":
    stock1 = Stock("AAPL")
    stock2 = Stock("GOOGL")
    portfolio = Portfolio([(stock1, Decimal("0.5")), (stock2, Decimal("0.5"))])
    portfolio.add_stock(stock1, 10)
    portfolio.add_stock(stock2, 20)
    rebalance = portfolio.rebalance()
    for stock, quantity in rebalance.items():
        if quantity > 0:
            print(f"Buy {quantity} shares of {stock}")
        else:
            print(f"Sell {-quantity} shares of {stock}")

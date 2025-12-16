class ExecutionEngine:
    def __init__(self, slippage=0.0):
        self.slippage = slippage

    def send_order(self, portfolio, symbol, quantity, price):
        executed_price = price * (1 + self.slippage)
        portfolio.cash -= executed_price * quantity
        portfolio.positions[symbol] = portfolio.positions.get(symbol, 0) + quantity

        return {
            'symbol': symbol,
            'quantity': quantity,
            'price': executed_price
        }

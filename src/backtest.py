class Backtester:
    def __init__(self, strategy, portfolio, execution_engine):
        self.strategy = strategy
        self.portfolio = portfolio
        self.execution_engine = execution_engine
        self.history = []

    def run(self, price_data):
        for i in range(len(price_data)):
            signals = self.strategy.generate_signals(price_data.iloc[:i+1])
            for sig in signals:
                trade = self.execution_engine.send_order(
                    self.portfolio,
                    sig['symbol'],
                    sig['quantity'],
                    sig['price']
                )
                self.history.append(trade)
        return self.history

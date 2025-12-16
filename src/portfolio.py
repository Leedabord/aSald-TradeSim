class Portfolio:
    def __init__(self, cash=200000):
        self.cash = cash
        self.positions = {}

    def update(self, signals):
        """
        Apply signals to portfolio
        """
        raise NotImplementedError
    
    def __repr__(self):
        return f"<Portfolio cash={self.cash}, positions={self.positions}>"
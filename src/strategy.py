class Strategy:
    def __init__(self):
        pass

    def generate_signals(self, price_data):
        raise NotImplementedError

    def __repr__(self):
        return f"<Strategy base class>"
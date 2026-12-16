class Item:
    @classmethod
    def make(cls, *, count: int) -> "Item":
        return cls()

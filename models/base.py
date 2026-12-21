
class Base:
    """Base class for all tracker objects."""

    _next_id = 1

    def __init__(self, name):
        self.id = Base._next_id
        Base._next_id += 1
        self.name = name

    def __str__(self):
        return f"{self.id}: {self.name}"

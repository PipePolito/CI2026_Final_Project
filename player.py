from icecream import ic

import sweepstone


class Player(sweepstone.Player):
    NAME = "PipePolito Sweeper"
    AUTHOR = "Felipe Rojas Diaz"
    POLITO_ID = "s352323"

    def __init__(self) -> None:
        super().__init__()

    def game_start(self, status: sweepstone.Status) -> None:
        ic()
        pass

    def play(self, status: sweepstone.Status) -> int:
        """Plays the smallest card that yields the highest-value capture."""
        pass
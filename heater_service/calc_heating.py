import logging
from heater_service.config import Config


class HeaterAlgorithm:
    def __init__(self) -> None:
        # holds the number of active heat sticks
        self.heat_state = 0
        self.start_idx = 0
        self.n_sticks = 3

        self.transmit_thresh = Config().input_threshhold_kW

    def change_starting_heat_stick(self):
        # increment starting heat stick and keep it in boundaries
        self.start_idx = (self.start_idx + 1) % self.n_sticks

    def create_heat_suggestion(self):
        sugg = [False, False, False]

        for i in range(self.heat_state):
            idx = (self.start_idx + i) % len(sugg)
            sugg[idx] = True

        return tuple(sugg)

    def add_measurement(self, transmit):
        if transmit >= self.transmit_thresh:
            updated_heat_state = self.heat_state + 1

        elif transmit < 0:
            updated_heat_state = self.heat_state - 1

        else:
            updated_heat_state = self.heat_state

        # keep heat state in boundaries
        if updated_heat_state > 3:
            updated_heat_state = 3
        elif updated_heat_state < 0:
            updated_heat_state = 0

        logging.info(
            f"New heat state: {updated_heat_state} | Old heat state {self.heat_state}"
        )

        self.heat_state = updated_heat_state
        return self.create_heat_suggestion()

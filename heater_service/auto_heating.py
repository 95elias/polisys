from heater_service.client import DataAcquisition
from datetime import datetime
from heater_service.config import Config
from heater_service.calc_heating import HeaterAlgorithm


class AutoHeating:
    def __init__(self) -> None:
        self.client = DataAcquisition()
        self.algo = HeaterAlgorithm()
        self.latest_ts = 0
        self.latest_valid_data_ts = 0
        self.latest_off = 0
        self.activated_once = False

        self.last_suggestion = (False, False, False)

    def update(self):
        # check if enough time gone by to calc new state
        ts = datetime.now().timestamp()
        if (ts - self.latest_ts) < (Config().measure_interval_min * 60):
            return self.last_suggestion

        self.latest_ts = ts
        data = self.client.get_data()

        # no new data acquired since last active read
        if data is None:
            # if there is no new data for a configured amount of time -> disable all heat sticks
            if (ts - self.latest_valid_data_ts) >= (Config().heater_timeout_min * 60):
                self.last_suggestion = (False, False, False)
            return self.last_suggestion
        self.latest_valid_data_ts = ts

        # feed algorithm
        sugg = self.algo.add_measurement(data)

        if sugg != (False, False, False):
            self.activated_once = True

        if sugg == (False, False, False):
            # store timestamp when all sticks shut down
            if self.last_suggestion != (False, False, False):
                self.latest_off = datetime.now().timestamp()

            # if the suggestion is to power off all sticks for long enough, set new heat stick
            if (ts - self.latest_off) >= (Config().random_reset_interval_min * 60):
                self.algo.change_starting_heat_stick()
                self.activated_once = False

        self.last_suggestion = sugg
        return sugg

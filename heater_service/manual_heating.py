import logging
from heater_service.config import Config
from datetime import datetime
from heater_service.gpio.button import Button


class ManualHeating:
    def __init__(self, button: Button) -> None:
        self.button = button
        self.heating_active = False
        self.reset_state = False

    def update(self):
        if not Config().manual_heating_enable:
            self.reset()
            return (False, False, False)

        if self.heating_active:
            cur_ts = datetime.now().timestamp()
            heating_dur_s = cur_ts - self.heating_start_ts

            if heating_dur_s >= (Config.manual_heating_period_min * 60):
                logging.info("Manual heating done.")
                self.reset()
                return (False, False, False)

        # check button state and enable heating if necessary
        if self.button.read_state() == 1:
            logging.info("Start manual heating...")
            self.heating_start_ts = datetime.now().timestamp()
            self.heating_active = True

        # either suggest to enable all heat sticks or none
        suggestion = (False, False, False)
        if self.heating_active:
            suggestion = (True, True, True)

        return suggestion

    def reset(self):
        # do not run reset twice
        if self.reset_state:
            return

        logging.info(f"Resetting manual heating...")
        self.reset_state = True
        self.heating_active = False

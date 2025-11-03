import time
from heater_service.config import Config
from heater_service.manual_heating import ManualHeating
from heater_service.auto_heating import AutoHeating
from heater_service.gpio.heat_sticks import HeatSticks
from heater_service.gpio.gpio import GPIOControl
from heater_service.gpio.button import Button


class Service:
    def __init__(self, gpios: GPIOControl) -> None:
        self.gpios = gpios
        self.auto_heating = AutoHeating()
        self.stick_control = HeatSticks(gpios)
        self.button = Button(gpios)
        self.manual_heating = ManualHeating(self.button)

    def run_forever(self):
        while True:
            Config.reload_config()
            time.sleep(Config().sw_frequency_s)

            if Config().system_enable:
                self.run()

    def run(self):
        # all algorithms give a suggestion
        manual_suggestion = self.manual_heating.update()
        auto_suggestion = self.auto_heating.update()

        # manual has priority
        new_state = auto_suggestion
        if manual_suggestion != (False, False, False):
            new_state = manual_suggestion

        # set new state
        self.stick_control.set_state(new_state)

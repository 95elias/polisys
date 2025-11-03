from heater_service.gpio.gpio import GPIOControl
from heater_service.config import Config


class HeatSticks:
    def __init__(self, gpios: GPIOControl) -> None:
        self.gpios = gpios
        self.state = None

        # use channel 1,2 and 3
        self.pins = [
            Config().heater_gpio_stick1,
            Config().heater_gpio_stick2,
            Config().heater_gpio_stick3,
        ]

        # init heat sticks
        for pin in self.pins:
            # we need to assert the pin to disable the relay
            gpios.setup_output_pin(pin, True)

    def set_stick_state(self, stick_idx, state):
        if state == True:
            self.enable_stick(self.pins[stick_idx])
        else:
            self.disable_stick(self.pins[stick_idx])

    def enable_stick(self, pin):
        # False == active heat stick
        self.gpios.set_pin(pin, False)

    def disable_stick(self, pin):
        # True == inactive heat stick
        self.gpios.set_pin(pin, True)

    def set_state(self, state):
        self.state = state
        for idx, s in enumerate(state):
            self.set_stick_state(idx, s)

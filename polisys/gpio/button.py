from polisys.gpio.gpio import GPIOControl
from polisys.config import Config
from polisys.gpio.gpio import PinInputCfg
from pydantic import BaseModel


class ButtonCfg(BaseModel):
    pin: PinInputCfg


class Button:
    def __init__(self, gpio: GPIOControl) -> None:
        self.gpios = gpio
        self.config = Config()

        # init GPIO button
        self.button_pin = self.config.manual_heating_gpio
        self.gpios.setup_input_pin(self.button_pin, True)

    def read_state(self):
        return self.gpios.read_pin(self.button_pin)

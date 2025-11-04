from polisys.gpio.gpio import GPIOControl
from pydantic import BaseModel
from polisys.gpio.gpio import PinOutputCfg

class HeatingRodCfg(BaseModel):
    pins: list[PinOutputCfg]


class HeatingRods:
    """Manages a list of heating rods."""
    def __init__(self, gpio_ctrl: GPIOControl, cfg: HeatingRodCfg) -> None:
        self._gpio_ctrl = gpio_ctrl
        self.state = None

        self.pins = cfg.pins

        # configure all pins
        for pin in self.pins:
            self._gpio_ctrl.setup_output_pin(pin)

    def set_stick_state(self, stick_idx, state):
        if state == True:
            self.enable_stick(self.pins[stick_idx])
        else:
            self.disable_stick(self.pins[stick_idx])

    def enable_stick(self, pin):
        # False == active heat stick
        self._gpio_ctrl.set_pin(pin, False)

    def disable_stick(self, pin):
        # True == inactive heat stick
        self._gpio_ctrl.set_pin(pin, True)

    def set_state(self, state):
        self.state = state
        for idx, s in enumerate(state):
            self.set_stick_state(idx, s)

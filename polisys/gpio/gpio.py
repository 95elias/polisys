import RPi.GPIO as GPIO
from pydantic import BaseModel

class PinInputCfg(BaseModel):
    pin: int
    pull_down: bool
    inverted: bool

class PinOutputCfg(BaseModel):
    pin: int
    inverted: bool
    default_logic: bool


class GPIOControl:
    def __init__(self) -> None:
        GPIO.setmode(GPIO.BCM)

        self.output_pins : list[PinOutputCfg] = []
        self.input_pins : list[PinInputCfg] = []

    def setup_output_pin(self, pin_cfg: PinOutputCfg):
        if pin_cfg.pin in self.output_pins or pin_cfg.pin in self.input_pins:
            raise RuntimeError(f"Pin {pin_cfg.pin} is already configured.")

        default_value = pin_cfg.default_logic
        if pin_cfg.inverted:
            default_value = not default_value

        GPIO.setup(pin_cfg.pin, GPIO.OUT, initial=default_value)

        self.output_pins.append(pin_cfg)

    def setup_input_pin(self, pin_cfg: PinInputCfg):
        if pin_cfg.pin in self.output_pins or pin_cfg.pin in self.input_pins:
            raise RuntimeError(f"Pin {pin_cfg.pin} is already configured.")

        if pin_cfg.pull_down:
            GPIO.setup(pin_cfg.pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
        else:
            GPIO.setup(pin_cfg.pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

        self.input_pins.append(pin_cfg)

    def set_pin_logic(self, pin_cfg: PinOutputCfg, logic: bool) -> None:
        if pin_cfg.pin not in self.output_pins:
            raise RuntimeError(f"Pin {pin_cfg.pin} is not an output pin.")

        # invert logic if pin is inverted
        if pin_cfg.inverted:
            logic = not logic

        GPIO.output(pin_cfg.pin, logic)

    def read_pin(self, pin_cfg: PinInputCfg) -> bool:
        if pin_cfg.pin not in self.input_pins:
            raise RuntimeError(f"Pin {pin_cfg.pin} is not an input pin.")
        
        raw_value = GPIO.input(pin_cfg.pin)

        if pin_cfg.inverted:
            return not raw_value
        
        return raw_value

    def __del__(self):
        GPIO.cleanup()

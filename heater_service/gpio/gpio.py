import RPi.GPIO as GPIO


class GPIOControl:
    def __init__(self) -> None:
        GPIO.setmode(GPIO.BCM)

        self.configured_opins = []
        self.configured_ipins = []

    def setup_output_pin(self, pin, default):
        if pin in self.configured_opins or pin in self.configured_ipins:
            raise RuntimeError(f"Pin {pin} is already configured.")

        GPIO.setup(pin, GPIO.OUT, initial=default)

        self.configured_opins.append(pin)

    def setup_input_pin(self, pin, pull_down):
        if pin in self.configured_opins or pin in self.configured_ipins:
            raise RuntimeError(f"Pin {pin} is already configured.")

        if pull_down:
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
        else:
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

        self.configured_ipins.append(pin)

    def set_pin(self, pin, state):
        if pin not in self.configured_opins:
            raise RuntimeError(f"Pin {pin} is not an output pin.")

        GPIO.output(pin, state)

    def read_pin(self, pin):
        if pin not in self.configured_ipins:
            raise RuntimeError(f"Pin {pin} is not an input pin.")
        
        return GPIO.input(pin)

    def __del__(self):
        GPIO.cleanup()

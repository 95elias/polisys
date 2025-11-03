import RPi.GPIO as GPIO
import logging
import datetime
import random
from heater_service.config import Config
from threading import Lock


class HeatControl:
    def __init__(self) -> None:
        self.timestamp_off = datetime.datetime.now()
        self.lock = Lock()
        self.old_state = 0

        # choose a random first heat stick after booting
        self.offset = random.randint(0, 2)
        self.random_used = False

        # heat stick to GPIO pin conversion table
        # 5,6,13
        self.stick_map = [16, 20, 21]

        # init GPIOs
        GPIO.setmode(GPIO.BCM)
        for pin in self.stick_map:
            GPIO.setup(pin, GPIO.OUT)

            # always reset pins at startup
            GPIO.output(pin, False)
            # print(GPIO.input(pin))

    def __del__(self):
        GPIO.cleanup()

    def set_heat_state(self, state: int):
        # state defines how many heat sticks shall be enabled

        # if the system is off for a period of time, a new random offset is chosen
        self.update_random_control(state)

        if state == self.old_state:
            logging.info("State did not change, nothing is done")
            return

        # enable an inactive stick
        if state == self.old_state + 1:
            stick_idx = (state + self.offset) % len(self.stick_map)
            self.set_stick_state(stick_idx, True)

        # disable an inactive stick
        elif state == self.old_state - 1:
            stick_idx = (state + self.offset) % len(self.stick_map)
            self.set_stick_state(stick_idx, False)

        else:
            raise RuntimeError(
                f"Strange state detected: Got {state}, old state is {self.old_state}"
            )

        # update state
        self.old_state = state

    def set_stick_state(self, stick: int, mode: bool):
        if mode:
            logging.info(f"Enabling stick {stick}")
        else:
            logging.info(f"Disabling stick {stick}")

        GPIO.output(self.stick_map[stick], mode)

    def update_random_control(self, state: int):
        # if all sticks a powered off, a new random offset is generated after a defined time
        if state == 0:
            # start controlling the time diff after the last stick is disabled
            if self.old_state == 1:
                self.timestamp_off = datetime.datetime.now()
                self.random_used = True

            if self.random_used:
                cur_time = datetime.datetime.now()
                diff = cur_time - self.timestamp_off
                diff_minutes = diff.seconds / 60

                if diff_minutes >= Config.random_reset_interval:
                    self.offset = random.randint(0, 2)
                    self.random_used = False
                    logging.info(
                        f"System is off for {diff_minutes} minutes, calculated a new random offset ({self.offset}) for the heat sticks."
                    )


if __name__ == "__main__":
    heat_control = HeatControl()

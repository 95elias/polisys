import logging

from heater_service.service import Service
from heater_service.gpio.gpio import GPIOControl
from heater_service.config import Config

logging.root.setLevel(logging.INFO)


logging.info("Started...")
gpios = GPIOControl()
Config.reload_config()
service = Service(gpios)
service.run_forever()

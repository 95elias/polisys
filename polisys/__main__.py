from polisys.service import Service
from polisys.gpio.gpio import GPIOControl
from polisys.config import Config
from polisys.gpio.heating_rods import HeatingRodCfg
from polisys.gpio.button import ButtonCfg
from pydantic import BaseModel
import argparse
from polisys.log import setup_logging
import yaml
from polisys.log import get_logger, LogLevel


class AppCfg(BaseModel):
    log_level: LogLevel
    heating_rods: HeatingRodCfg
    button: ButtonCfg


def run_app(app_cfg: AppCfg):

    # init logging
    setup_logging(app_cfg.log_level)
    logger = get_logger("polisys.")
    logger.debug("Loaded config: %s", app_cfg)

    exit()

    logger.info("Started...")
    gpios = GPIOControl()
    Config.reload_config()
    service = Service(gpios)
    service.run_forever()


if __name__ == "__main__":

    # load config file with argument parser
    parser = argparse.ArgumentParser(description="Polis heating system service")
    parser.add_argument(
        "-c", "--config", type=str, required=True, help="Config file path"
    )
    args = parser.parse_args()
    with open(args.config) as f:
        app_cfg = AppCfg(**yaml.safe_load(f))

    run_app(app_cfg)

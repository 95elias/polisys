from unittest.mock import Mock, patch, MagicMock

MockRPi = MagicMock()
modules = {"RPi": MockRPi, "RPi.GPIO": MockRPi.GPIO}
patcher = patch.dict("sys.modules", modules)
patcher.start()

from polisys.config import Config
import pytest
from polisys.__main__ import run_app
from polisys.__main__ import AppCfg
from polisys.log import LogLevel
from polisys.gpio.button import ButtonCfg
from polisys.gpio.heating_rods import HeatingRodCfg
from pathlib import Path
import yaml

TEST_CONFIG = Path("storage/config/test.yaml")


@pytest.fixture
def service():
    with open(TEST_CONFIG) as f:
        app_cfg = AppCfg(**yaml.safe_load(f))

    run_app(app_cfg)

    # mocking
    meter_data = Mock(return_value=[0, 0, 0, 0])
    service.auto_heating.client.acquire = meter_data
    service.manual_heating.button = Mock()

    return service

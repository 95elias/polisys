from heater_service.config import Config
import pytest
from heater_service.service import Service
from unittest.mock import Mock, patch


@pytest.fixture(autouse=True)
def config_init():
    Config.sw_frequency_s = 0.001
    Config.reload_config()


@pytest.fixture
def service():
    service = Service(Mock())

    # mocking
    meter_data = Mock(return_value=[0, 0, 0, 0])
    service.auto_heating.client.acquire = meter_data
    service.manual_heating.button = Mock()

    return service

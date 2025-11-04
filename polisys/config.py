import yaml
from pydantic import BaseModel

class Config(BaseModel):
    system_enable :bool
    measure_interval_min: float
    heater_timeout_min: float
    average_period_s: float

    heater_enable: bool
    heater_gpio_stick1: int
    heater_gpio_stick2: int
    heater_gpio_stick3: int
    random_reset_interval_min: float

    manual_heating_enable: bool
    manual_heating_gpio: int
    manual_heating_period_min: float

    input_threshhold_kW: int

    sw_frequency_s: int = 1

    @staticmethod
    def reload_config():
        config_file = "config.yaml"
        with open(config_file) as f:
            data = yaml.safe_load(f)

        Config.system_enable = data["MessConfig"]["Aktiv"]
        Config.measure_interval_min = data["MessConfig"]["Messinterval_Minuten"]
        Config.heater_timeout_min = data["MessConfig"]["DataTimeout_Minuten"]
        Config.average_period_s = data["MessConfig"]["Durchschnitt_Sekunden"]

        Config.heater_enable = data["HeizstäbeConfig"]["Aktiv"]
        Config.heater_gpio_stick1 = data["HeizstäbeConfig"]["GPIO_Stab1"]
        Config.heater_gpio_stick2 = data["HeizstäbeConfig"]["GPIO_Stab2"]
        Config.heater_gpio_stick3 = data["HeizstäbeConfig"]["GPIO_Stab3"]
        Config.random_reset_interval_min = data["HeizstäbeConfig"][
            "Zufallsheizstabreset_Minuten"
        ]
        Config.input_threshhold_kW = data["HeizstäbeConfig"]["Einspeiseschranke"]

        Config.manual_heating_enable = data["TasterConfig"]["Aktiv"]
        Config.manual_heating_gpio = data["TasterConfig"]["GPIO"]
        Config.manual_heating_period_min = data["TasterConfig"]["Heizminuten"]


# TasterConfig:
#     Aktiv: false
#     GPIO: 13
#     Heizminuten: 60

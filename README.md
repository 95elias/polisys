# Raspi GPIO connection

Channel number 	RPi pin number 	wiringPi 	BCM 	Description
Channel label 	29 	P21 	5 	Channel 1
Channel label 	31 	P22 	6 	Channel 2
Channel label 	33 	P23 	13 	Channel 3
Channel label 	36 	P27 	16 	Channel 4
Channel label 	35 	P24 	19 	Channel 5
Channel label 	38 	P28 	20 	Channel 6
Channel label 	40 	P29 	21 	Channel 7
Channel label 	37 	P25 	26 	Channel 8 


# Data example 
{
  'version': '0.8.2',
  'generator': 'vzlogger',
  'data': [
      {
          'uuid': '57acbef0-88a9-11e4-934f-6b0f9ecd95a2',
          'last': 1690377075893,
          'interval': 1,
          'protocol': 'oms',
          'tuples': [[1690377075893, 248]]
      },
      {
          'uuid': '57acbef0-88a9-11e4-934f-6b0f9ecd95a8',
          'last': 1690377075893,
          'interval': 1,
          'protocol': 'oms',
          'tuples': [[1690377075893, 0]]
      }
  ]
}


# Tests
python3 -m pytest test/test_service.py -s -o log_cli=true -o log_cli_level=DEBUG --cov=heater_service --cov-report term-missing

# Logs
journalctl -u heater -e --follow

# Setup checklist

Config einrichten

papa key: 57F732EFFEF604B6715B9212FF0E04D3
poli key: 4D4D15831E9E543E78A9CD7E3129AF3D





    
# Offene Punkte
Es wird viel eingespeist -> button wurde gedrückt -> manuelles Heizen läuft für konfigurierte Zeit
Algorithm schlägt vor alle Heizstäbe einzuschalten -> Was ist zu tun wenn manuell Heizzeit ausläuft

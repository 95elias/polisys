# Inbetriebnahme
1. connection to raspi
2. set gpios
    - check LEDs
    - set other GPIOs to 0 ?
3. taster anschließen und lesen?
4. daten vom smartmeter (vzlogger -f)
    key vom poli einspielen
    papa key: 57F732EFFEF604B6715B9212FF0E04D3
    poli key: 4D4D15831E9E543E78A9CD7E3129AF3D
   

# start vzlogger
vzlogger -f


# read data
http get localhost:8081

# get timestamp and data from json

# compare timestamp

# do somethinng in eg software


# TODO
# logrotate: no log is done at log level 0
# nach X mal aufwecken keine neuen Werte -> heizstäbe ausschalten weiter anfragen
# alle Werte X sekunden zurück werden mitgenommen
# PINS invertieren (1 is LEDs aus)

# DONE
# komischer fall:
# einspeise :1422
# bezug :385
# is ganz normal (einfnach subtrahieren)

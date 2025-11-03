#!/bin/bash

# killall all vzloggers before starting
killall -9 vzlogger
vzlogger -c vzlogger.conf

# give server time to start
sleep 3 

python -m heater_service

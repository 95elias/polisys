from heater_service.service import Service
from unittest.mock import Mock


def test_manual_heating(service: Service):
    # default
    service.run()
    assert service.stick_control.state == (False, False, False)

    # hit button
    service.manual_heating.button.read_state = Mock(return_value=1)
    service.run()
    assert service.stick_control.state == (True, True, True)
    service.manual_heating.button.read_state = Mock(return_value=0)

    # make sure it stays a few runs
    for i in range(100):
        service.run()
        assert service.stick_control.state == (True, True, True)

    # simulate that the time ran out
    service.manual_heating.heating_start_ts = 0
    service.run()
    assert service.stick_control.state == (False, False, False)


def input_data(service: Service, inp, outp, ts, exp_state=None):
    service.auto_heating.latest_ts = 0
    service.auto_heating.client.acquire = Mock(return_value=(inp, ts, outp, ts))
    service.run()

    if exp_state is not None:
        assert service.stick_control.state == exp_state


def test_auto_heating(service: Service):
    # default
    service.run()
    assert service.stick_control.state == (False, False, False)

    # threshhold not reached
    input_data(service, 0, 1000, 100, (False, False, False))

    # threshhold reached (but average is below)
    input_data(service, 0, 3000, 101, (False, False, False))

    # threshhold reached after average level
    input_data(service, 0, 3000, 200, (True, False, False))

    # no new data (state stays the same)
    input_data(service, 0, 3000, 200, (True, False, False))

    # enable stick 2
    input_data(service, 0, 3000, 300, (True, True, False))

    # enable stick 3
    input_data(service, 0, 3000, 400, (True, True, True))

    # try to enable another one
    input_data(service, 0, 3000, 500, (True, True, True))

    # until 0 there should nothing happen
    input_data(service, 0, 0, 600, (True, True, True))

    # disable stick 3
    input_data(service, 1000, 0, 700, (True, True, False))

    # disable stick 2
    input_data(service, 1000, 0, 800, (True, False, False))

    # disable stick 1
    input_data(service, 1000, 0, 900, (False, False, False))

    # try to disable another one
    input_data(service, 1000, 0, 1000, (False, False, False))

    # enable one again to check if it the first one again
    input_data(service, 0, 3000, 1100, (True, False, False))

    # disable to prepare for stick switching
    input_data(service, 1000, 0, 1200, (False, False, False))

    # stick switching
    service.auto_heating.latest_off = 0
    input_data(service, 0, 1500, 1201)

    # check that the second stick is used now
    input_data(service, 0, 3000, 1300, (False, True, False))

    # enable stick 2
    input_data(service, 0, 3000, 1400, (False, True, True))

    # enable stick 3
    input_data(service, 0, 3000, 1500, (True, True, True))

    # disable stick 3
    input_data(service, 1000, 0, 1600, (False, True, True))

    # disable stick 2
    input_data(service, 1000, 0, 1700, (False, True, False))

    # disable stick 1
    input_data(service, 1000, 0, 1800, (False, False, False))


def test_manual_has_priority(service):
    # enable 1 stick
    input_data(service, 0, 3000, 100, (True, False, False))

    # hit button
    service.manual_heating.button.read_state = Mock(return_value=1)
    service.run()
    assert service.stick_control.state == (True, True, True)
    service.manual_heating.button.read_state = Mock(return_value=0)

    # simulate that the time ran out
    service.manual_heating.heating_start_ts = 0
    service.run()
    assert service.stick_control.state == (True, False, False)


def test_no_input_data_timeout(service: Service):
    # enable 1 stick
    input_data(service, 0, 3000, 100, (True, False, False))

    # simulate time ran out
    service.auto_heating.latest_valid_data_ts = 0
    # inputting the same data will be ignored
    input_data(service, 0, 3000, 100, (False, False, False))

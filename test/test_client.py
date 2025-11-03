from heater_service.client import DataPoint


def test_average():
    dp = DataPoint()

    for i in range(200):
        dp.add_point(i * 10, i)

    # the last 30 data points matter
    manual_sum = 0
    for i in range(200):
        if i >= 169:
            manual_sum += i * 10
    manual_avg = manual_sum / 31

    assert dp.get_act_value() == manual_avg

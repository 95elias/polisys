import requests
import logging
from heater_service.config import Config


class DataPoint:
    def __init__(self) -> None:
        self.max_len = 100
        self.values = []
        self.timestamps = []

    def get_act_value(self):
        # calc lower boundary
        thresh = self.timestamps[-1] - Config.average_period_s

        avg_list = []
        for idx, val in enumerate(self.values):
            if self.timestamps[idx] >= thresh:
                avg_list.append(val)

        return sum(avg_list) / len(avg_list)

    def add_point(self, value, ts) -> bool:
        # first data point
        if len(self.values) == 0:
            self.values.append(value)
            self.timestamps.append(ts)
            return True

        # get latest tiemstamp for comparison
        latest_ts = self.timestamps[-1]

        # check new timestamp
        if ts < latest_ts:
            logging.error(
                "New data point has a time stamp older than the latest one -> ignore it."
            )
            return False

        # having no new data is acceptable
        elif ts == latest_ts:
            return False

        # there is real new data
        elif ts > latest_ts:
            # remove oldest value if the list is too large
            if len(self.values) > self.max_len:
                self.values.pop(0)
                self.timestamps.pop(0)

            self.values.append(value)
            self.timestamps.append(ts)
            return True


class DataAcquisition:
    def __init__(self) -> None:
        self.output_uuid = "57acbef0-88a9-11e4-934f-6b0f9ecd95a2"
        self.input_uuid = "57acbef0-88a9-11e4-934f-6b0f9ecd95a8"

        self.data_point = DataPoint()

        self.output_last_timestamp = 0
        self.input_last_timestamp = 0

    def acquire(self):
        resp = requests.get("http://localhost:8081")
        js = resp.json()

        data_point_list = js["data"]

        output_point = self.find_point(data_point_list, self.output_uuid)
        input_point = self.find_point(data_point_list, self.input_uuid)

        try:
            output_ts = output_point["tuples"][0][0]
            output_W = output_point["tuples"][0][1]
            input_ts = input_point["tuples"][0][0]
            input_W = input_point["tuples"][0][1]
            return input_W, input_ts, output_W, output_ts
        except:
            # could be that the smart meter does not provide data at startup
            return 0, 0, 0, 0

    def get_data(self):
        input_W, input_ts, output_W, output_ts = self.acquire()

        if input_ts == 0 and output_ts == 0:
            return None

        # timestamp diff higher than 5 seconds between output and input are illegal
        if abs(output_ts - input_ts) > 5:
            logging.warning(
                "Timestamps of output and input differ by higher than 5 seconds - ignore data"
            )
            return None

        # the service will do all calculations on the output value
        # if the value is negative, there is an input happening
        val = output_W - input_W

        success = self.data_point.add_point(val, max(input_ts, output_ts))

        # check data for quality log message
        if not success:
            logging.info("No new data has been acquired (timestamp is the same)")
            return None

        # return the average val
        avg_val = self.data_point.get_act_value()
        logging.info(f"New data acquired: avg={avg_val} (O={output_W}, I={input_W})")
        return avg_val

    def find_point(self, point_list, id):
        for point in point_list:
            if point["uuid"] == id:
                return point

        else:
            raise RuntimeError("UUID '{id}'was not found in data points")

# import the necessary modules and libraries
import json, unittest, datetime

# use the open function to open and read the three json files
with open("./data-1.json", "r", encoding="utf-8") as f:
    jsonData1 = json.load(f)

with open("./data-2.json", "r", encoding="utf-8") as f:
    jsonData2 = json.load(f)

with open("./data-result.json", "r", encoding="utf-8") as f:
    jsonExpectedResult = json.load(f)


# convert json data from format 1 to the expected unified format
def convertFromFormat1(jsonObject):

    # IMPLEMENT: Conversion From Type 1
    # The address field is a slash-separated string; split it into its five parts
    addressParts = jsonObject["address"].split("/")

    result = {
        "sensorID": jsonObject["sensorID"],
        "sensorType": jsonObject["sensorType"],
        "timestamp": jsonObject["timestamp"],  # already in ms since epoch
        "address": {
            "country": addressParts[0],    # extract country from address string
            "city": addressParts[1],       # extract city from address string
            "district": addressParts[2],   # extract district from address string
            "building": addressParts[3],   # extract building from address string
            "unit": addressParts[4]        # extract unit from address string
        },
        "readings": {
            "state": jsonObject["currentState"],      # rename currentState -> state
            "battery": jsonObject["batteryLevel"]     # rename batteryLevel -> battery
        }
    }
    return result


# convert json data from format 2 to the expected unified format
def convertFromFormat2(jsonObject):

    # IMPLEMENT: Conversion From Type 2
    # The timestamp is an ISO 8601 string; convert it to milliseconds since epoch
    dt = datetime.datetime.strptime(jsonObject["timestamp"], "%Y-%m-%dT%H:%M:%S.%fZ")
    timestamp = round((dt - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)

    result = {
        "sensorID": jsonObject["sensor"]["id"],    # nested under "sensor"
        "sensorType": jsonObject["sensor"]["type"],
        "timestamp": timestamp,                    # converted to ms since epoch
        "address": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "district": jsonObject["district"],
            "building": jsonObject["building"],
            "unit": jsonObject["unit"]
        },
        "readings": jsonObject["readings"]         # already in the correct shape
    }
    return result


def main(jsonObject):

    result = {}

    # Format 2 objects contain a nested "sensor" key; Format 1 objects do not
    if jsonObject.get("sensor") is None:
        result = convertFromFormat1(jsonObject)
    else:
        result = convertFromFormat2(jsonObject)

    return result


# ---------------------------------------------------------------------------
# Unit tests
# ---------------------------------------------------------------------------
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        """Round-trip the expected result through JSON to confirm test setup."""
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        """Format 1 (flat address string, currentState, batteryLevel) converts correctly."""
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, "Converting from Type 1 failed")

    def test_dataType2(self):
        """Format 2 (nested sensor, ISO timestamp, top-level address fields) converts correctly."""
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, "Converting from Type 2 failed")


if __name__ == "__main__":
    unittest.main()
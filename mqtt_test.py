# mqtt_test.py

import paho.mqtt.client as mqtt

client = mqtt.Client()

client.connect(
    "10.118.245.4",
    1883,
    60
)

print("CONNECTED")
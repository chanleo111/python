import paho.mqtt.client as mqtt
import time
import random
import json

# test broker
BROKER = "broker.emqx.io"
PORT = 1883
TOPIC_LIGHT = "building/room1/light_sensor"
TOPIC_OCCUPANCY = "building/room1/occupancy"

# modify this: add CallbackAPIVersion.VERSION1
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "SensorSimulator")
client.connect(BROKER, PORT, 60)

print("simulation sensor start...Ctrl+C will be stop")

try:
    while True:
        # simulation light (0-100 lux)
        light_level = random.randint(0, 100)
        # simulation occupy(0=false, 1=true)
        occupancy = random.choice([0, 1]) if random.random() > 0.3 else 1  # 偏向有人

        payload_light = json.dumps({"light": light_level, "timestamp": time.time()})
        payload_occ = json.dumps({"occupied": occupancy, "timestamp": time.time()})

        client.publish(TOPIC_LIGHT, payload_light)
        client.publish(TOPIC_OCCUPANCY, payload_occ)

        print(f"status → light: {light_level} lux | occupy: {occupancy}")
        
        time.sleep(5)

except KeyboardInterrupt:
    print("stop sensor")
    client.disconnect()
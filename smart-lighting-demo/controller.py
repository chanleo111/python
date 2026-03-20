import paho.mqtt.client as mqtt
import json
import time

BROKER = "broker.emqx.io"
PORT = 1883
TOPIC_LIGHT = "building/room1/light_sensor"
TOPIC_OCCUPANCY = "building/room1/occupancy"

# change this add the CallbackAPIVersion.VERSION2
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, "BuildingController")

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("connected broker")
        client.subscribe(TOPIC_LIGHT)
        client.subscribe(TOPIC_OCCUPANCY)
    else:
        print(f"connect fail！error rc = {rc}（please check the internet）")
def on_message(client, userdata, msg,properties=None):
    topic = msg.topic
    try:
        payload = json.loads(msg.payload.decode())
    except:
        print("Json fail")
        return
    # state track
    global current_light, current_occupancy
    if topic == TOPIC_LIGHT:
        current_light = payload.get("light", current_light)
    elif topic == TOPIC_OCCUPANCY:
        current_occupancy = payload.get("occupied", current_occupancy)

    # auto light 
    if 'current_light' in globals() and 'current_occupancy' in globals():
        should_on = (current_light < 50) and (current_occupancy == 1)
        action = "ON" if should_on else "OFF"
        
        print(f"status → light :{current_light} | occupy:{current_occupancy} → status: {action}")
        
        # send the control message
        #client.publish(TOPIC_CONTROL, json.dumps({"light": action}))

current_light = 100
current_occupancy = 0

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_forever()
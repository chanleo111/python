Automatic lighting system

#description
use Python + MQTT simulation iot automatic lighting system，accord smart building application:
- Sensors transmit illuminance (0-100 lux) and occupancy status (0/1) every 5 seconds
- Backend information rule-based Lighting Control
- Light < 50 and someone → start light
- Other situation → close light

#run
1. pip install paho-mqtt
2. open two terminal 
   - python sensor_simulator.py
   - python controller.py
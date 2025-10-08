import paho.mqtt.client as mqtt
import logging

sensor_data = {}

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT broker")
        client.subscribe("smartweather/sensors/#")
    else:
        print(f"Failed to connect to MQTT broker: {rc}")

def on_message(client, userdata, msg):
    try:
        sensor_data[msg.topic] = msg.payload.decode()
    except Exception as e:
        print(f"Error processing MQTT message: {e}")

def start_mqtt():
    try:
        client = mqtt.Client()
        client.on_connect = on_connect
        client.on_message = on_message
        client.connect("broker.hivemq.com", 1883, 60)
        client.loop_start()
        print("MQTT client started successfully")
        return True
    except Exception as e:
        print(f"MQTT connection failed: {e} - continuing without MQTT")
        return False
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hivemq.settings")
import django
django.setup()

from hivemq.models import SensorData
import json
import paho.mqtt.client as mqtt


BROKER = "207b716636fd44df8ca523f26d592fd9.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "KukuKonnect"
PASSWORD = "Kuku@2025"
TOPICS = ["esp32/response", "esp32/status"]

def handle_message(topic, data):
    if topic == "esp32/response":
        temperature = data["temperature"]["value"]
        humidity = data["humidity"]["value"]
        print(":satellite_antenna: Backend Received Sensor Data:")
        print(f"  Temperature: {temperature} °C → {data['temperature']['status']}")
        print(f"  Humidity: {humidity} % → {data['humidity']['status']}\n")
        
     
        SensorData.objects.create(temperature=temperature, humidity=humidity)
        print("Data saved to database")

    elif topic == "esp32/status":
        print(":information_source: Device Status Report:")
        print(json.dumps(data, indent=2))

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(":white_check_mark: Connected to HiveMQ")
        for topic in TOPICS:
            client.subscribe(topic)
            print(f":satellite_antenna: Subscribed to {topic}")
    else:
        print(":x: Connection failed with code", rc)



def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode()
        data = json.loads(payload)
        handle_message(msg.topic, data)
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON from message payload.")
    except Exception as e:
        print("Error processing message:", e)
        
        print(f"Received message `{msg.payload.decode()}` from topic `{msg.topic}`")



client = mqtt.Client()
client.username_pw_set(USERNAME, PASSWORD)
client.tls_set()
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT)
client.loop_forever()

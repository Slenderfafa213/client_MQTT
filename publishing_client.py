import time
import paho.mqtt.client as mqtt
import ssl


broker = "d6d23c92bc89432baca1b768bc7bf729.s1.eu.hivemq.cloud"
port = 8883
username = "hivemq.webclient.1758292192693"
password = "By8!.pPLnYlDI0h17;>e"
topic = "#"

client = mqtt.Client(protocol=mqtt.MQTTv311)

client.username_pw_set(username, password)

client.tls_set(tls_version=ssl.PROTOCOL_TLS)

client.connect(broker, port, 60)

topics = {
    "globalcode/decimal": ["22.5", "23.0", "23.5"],
    "globalcode/percentage": ["60%", "62%", "65%"],
    "globalcode/string": ["System online", "All clear", "Warning!"],
}

for i in range(3):  # send 3 rounds of messages
    for topic, messages in topics.items():
        message = messages[i]
        client.publish(topic, message)
        print(f"Published '{message}' to topic '{topic}'")
    time.sleep(2)

client.disconnect()

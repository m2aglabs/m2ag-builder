import logging
import paho.mqtt.client as mqtt
import json
from time import sleep
from sys import exit

from device.core import Core
from api.config import Config
from config.secrets import secrets


# The callback for when the client receives a CONNACK response from the server.
def on_connect(client, userdata, code, rc):
    print("Connected with result code " + str(rc))
    # Subscribing in on_connect() means that if we lose the connection and
    # reconnect then subscriptions will be renewed.
    client.subscribe(f'{prefix}/cmd/#')


# The callback for when a PUBLISH message is received from the server.
def on_message(client, userdata, msg):
    # print(msg.topic + " " + str(msg.payload))
    try:
        cmd = json.loads(msg.payload)
    except:
        logging.error("bad command: " + str(msg.payload))

    

    logging.debug(json.dumps(cmd))
    # TODO: check for proper format
    if cmd["t"] in core.components:
        core.components[cmd["t"]].dispatch(cmd)


def publish(topic, payload):
    # TODO: add timestamp.
    '''for _d in payload:
        client.publish(f'{prefix}/{topic}/{_d}', payload[_d], qos=2, retain=True)
        client.publish(f'{prefix}/data/{_d}', json.dumps({ "value": payload[_d]}) , qos=2, retain=True)'''

    if "t" in payload:
        client.publish(f'{prefix}/rsp', json.dumps(payload), qos=0, retain=True)
    else:
        client.publish(f'{prefix}/data/{topic}', json.dumps(payload), qos=0, retain=True)


if __name__ == '__main__':
    # TODO: error check
    print('m2ag.labs core service 0.2.0')
    print('copyright 2021 https://m2aglabs.com')
    config = Config.get_server_config()
    logging.basicConfig(
        level=config['log_level'],
        format="%(asctime)s %(filename)s:%(lineno)s %(levelname)s %(message)s"
    )
    prefix = config.get('prefix')
    client = None
    try:
        client = mqtt.Client(config.get('id'), protocol=mqtt.MQTTv311, transport="tcp")
        client.username_pw_set(username=secrets.get('mqtt_id'),password=secrets.get('mqtt_password'))
        if secrets.get('mqtt_tls'):
            client.tls_set(ca_certs=secrets.get('mqtt_ca'))
            if secrets.get('mqtt_insecure'):
                client.tls_insecure_set(True)    
        client.connect(secrets.get('mqtt_broker'), secrets.get('mqtt_port'), secrets.get('mqtt_ka'))
        client.on_connect = on_connect
        client.on_message = on_message
    except:
        logging.error('mqtt config error -- check your settings')
        exit()
    core = Core(config, logging, publish)
    # Blocking call that processes network traffic, dispatches callbacks and
    # handles reconnecting.
    # Other loop*() functions are available that give a threaded interface and a
    # manual interface.
    try:
        client.loop_forever()
    except KeyboardInterrupt:
        for i in core.components:
            core.components[i].stop()

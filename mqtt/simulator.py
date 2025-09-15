#!/usr/bin/env python3
import time, json, argparse, random
import paho.mqtt.client as mqtt
from datetime import datetime

parser = argparse.ArgumentParser()
parser.add_argument('--broker', default='localhost')
parser.add_argument('--port', type=int, default=1883)
parser.add_argument('--team', default='t1')
parser.add_argument('--player', default='p1')
parser.add_argument('--interval', type=float, default=1.5)
parser.add_argument('--match', default='match123')
args = parser.parse_args()

client = mqtt.Client()
client.connect(args.broker, args.port, 60)

events = ['pass','shot_on_goal','goal','foul','save']

try:
    while True:
        ev = random.choice(events)
        payload = {
            'match_id': args.match,
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'event_type': ev,
            'player_id': args.player,
            'team_id': args.team,
            'x': round(random.uniform(0,100),2),
            'y': round(random.uniform(0,50),2),
            'meta': {'speed': round(random.uniform(0,30),2)}
        }
        topic = f"match/{args.match}/event"
        client.publish(topic, json.dumps(payload))
        print('published', topic, payload)
        time.sleep(args.interval)
except KeyboardInterrupt:
    client.disconnect()
    print('simulator stopped')
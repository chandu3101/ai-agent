import urllib.request
import json
import time

def send_msg(msg):
    time.sleep(1) # wait for server to breathe
    req = urllib.request.Request('http://localhost:8000/chat', json.dumps({'message': msg}).encode(), {'Content-Type': 'application/json'})
    resp = urllib.request.urlopen(req).read()
    return json.loads(resp)

with open('test_output.txt', 'w') as f:
    f.write("--- Step 1: Init Email ---\n")
    r1 = send_msg("send an mail")
    f.write(json.dumps(r1) + "\n")

    f.write("\n--- Step 2: Provide To ---\n")
    r2 = send_msg("alex@xyc.com")
    f.write(json.dumps(r2) + "\n")

    f.write("\n--- Step 3: Provide Subject ---\n")
    r3 = send_msg("Testing the new system")
    f.write(json.dumps(r3) + "\n")

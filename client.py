import sounddevice as sd
import websocket

ws = websocket.WebSocket()
ws.connect("ws://127.0.0.1:8000/ws")


def callback(indata, frames, time, status):
    ws.send(indata.tobytes())


with sd.InputStream(callback=callback):
    while True:
        msg = ws.recv()
        print(msg)

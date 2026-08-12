import asyncio
import json
import websockets


SERVER = "ws://127.0.0.1:8765"

coordinates = {
    "x": 0.0,
    "y": 0.0,
    "z": 0.0
}

async def receive_coordinates():
    while True:
        try:
            print("Connecting to Minecraft...")

            async with websockets.connect(SERVER) as websocket:
                print("Connected to Minecraft!")

                async for message in websocket:
                    data = json.loads(message)

                    x = data["x"]
                    y = data["y"]
                    z = data["z"]

                    coordinates["x"] = x
                    coordinates["y"] = y
                    coordinates["z"] = z


                    #print(f"X: {x:.2f}, Y: {y:.2f}, Z: {z:.2f}")

        except (ConnectionRefusedError, OSError):
            print("Minecraft is not available. Retrying in 2 seconds...")
            await asyncio.sleep(2)

        except websockets.ConnectionClosed:
            print("Minecraft disconnected. Retrying in 2 seconds...")
            await asyncio.sleep(2)

        except json.JSONDecodeError:
            print("Received invalid JSON. Ignoring message.")


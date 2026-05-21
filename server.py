import asyncio
import websockets

BINANCE_URL = "wss://stream.binance.com:9443/ws/btcusdt@depth"

clients = set()

async def binance_listener():
    while True:
        try:
            async with websockets.connect(BINANCE_URL) as ws:
                async for message in ws:
                    for client in clients:
                        try:
                            await client.send(message)
                        except:
                            pass
        except Exception as e:
            print("Reconnecting to Binance...", e)
            await asyncio.sleep(5)

async def client_handler(websocket):
    clients.add(websocket)
    print("Client connected")

    try:
        await websocket.wait_closed()
    finally:
        clients.remove(websocket)
        print("Client disconnected")

async def main():
    server = await websockets.serve(client_handler, "0.0.0.0", 8000)
    asyncio.create_task(binance_listener())
    await server.wait_closed()

asyncio.run(main())

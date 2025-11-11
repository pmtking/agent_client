import asyncio, json
import websockets
from handlers.screenshot import handle_screenshot
from handlers.metrics import handle_metrics
from handlers.command import handle_command
from handlers.status import handle_status
async def agent_handler  (ws , path) :
    async for message in ws : 
        try:
            data = json.loads(message)
            msg_type = data.get("type")
        except Exception as e :
            print("خطا در پردازش")
            
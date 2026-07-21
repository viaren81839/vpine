# Fill API_URL and API_KEY in .env
import aiohttp, asyncio, logging
from config import API_URL, API_KEY
logger=logging.getLogger(__name__)
class APIManager:
    @staticmethod
    async def check_number(number):
        params={"number":number,"key":API_KEY}
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=30)) as s:
            try:
                async with s.get(API_URL,params=params) as r:
                    return await r.json()
            except Exception as e:
                return {"status":"failed","error":str(e)}

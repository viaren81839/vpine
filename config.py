import os
from dotenv import load_dotenv
load_dotenv()
BOT_TOKEN=os.getenv("BOT_TOKEN","")
API_URL=os.getenv("API_URL","")
API_KEY=os.getenv("API_KEY","")
CHANNEL_ID=os.getenv("CHANNEL_ID","")
CHANNEL_LINK=os.getenv("CHANNEL_LINK","")
OWNER_USERNAME=os.getenv("OWNER_USERNAME","")
ADMIN_IDS=[int(x) for x in os.getenv("ADMIN_IDS","").split(",") if x]
FREE_CREDITS=10
SEARCH_COST=1
REFERRAL_BONUS=5
PRICE_PLANS={"basic":{"credits":20,"bonus":0,"price":10},
"standard":{"credits":50,"bonus":10,"price":25},
"premium":{"credits":100,"bonus":35,"price":50},
"pro":{"credits":200,"bonus":75,"price":100}}

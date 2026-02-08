import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "100"))

DEVS = list(map(int, os.getenv("DEVS", "8034783687").split()))

API_ID = int(os.getenv("API_ID", "34126754"))

API_HASH = os.getenv("API_HASH", "bc0c06004a1cb76030a5b65431b71f10")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8570039444:AAHIU4cRAOnxwAZBStIwvnPiS6ml8wkfAwE")

OWNER_ID = int(os.getenv("OWNER_ID", "8034783687"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1003582366332 -3898869896").split()))

RMBG_API = os.getenv("RMBG_API", "a6qxsmMJ3CsNo7HyxuKGsP1o")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://ibnumuzakim7:ibnumuzakim132@ibnumuzakim.sbwnig8.mongodb.net/")

LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-4912568273"))

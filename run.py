from api.main import app
from database.base import Base
from database.db import engine
import database.models  # РІР°Р¶РЅРѕ, С‡С‚РѕР±С‹ РјРѕРґРµР»Рё Р·Р°РіСЂСѓР·РёР»РёСЃСЊ

Base.metadata.create_all(bind=engine)

import uvicorn

if __name__ == "__main__":
    uvicorn.run("api.main:app", host="127.0.0.1", port=8000, reload=True)
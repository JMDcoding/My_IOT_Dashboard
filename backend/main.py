"""from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from app.routes import router

app = FastAPI()

# Connexion MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["iot_dashboard"]

# On inclut le router
app.include_router(router)

# Optionnel : route de test rapide
@app.get("/test-db")
async def test_db():
    info = await db.list_collection_names()
    return {"collections": info}

@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API IoT"}

"""
"""
from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from app.routes import router   # ⚠️ adapte si ton fichier est dans un package app/

app = FastAPI()

# Connexion MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["iot_dashboard"]

# Inclure le router
app.include_router(router)

# Optionnel : route racine
@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API IoT"}

# Test MongoDB
@app.get("/test-db")
async def test_db():
    info = await db.list_collection_names()
    return {"collections": info}
"""
"""from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from app.routes import router   # ✅ importe depuis le sous-dossier app

app = FastAPI()

# Connexion MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["iot_dashboard"]

# Inclure le router
app.include_router(router)

# Optionnel : route racine
@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API IoT"}

# Test MongoDB
@app.get("/test-db")
async def test_db():
    info = await db.list_collection_names()
    return {"collections": info}
"""
from fastapi import FastAPI
from app.routes import router  # ✅ importe tes routes

app = FastAPI()

# Inclure les routes
app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API IoT 🚀"}

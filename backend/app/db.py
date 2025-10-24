"""from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["capteurs_db"]
collection = db["mesures"]

# Insérer une donnée
collection.insert_one({
    "timestamp": "2025-08-25T10:00:00Z",
    "temperature": 22.5,
    "humidity": 55.2
})
"""
from motor.motor_asyncio import AsyncIOMotorClient

# Connexion MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["iot_dashboard"]  # ou capteurs_db si tu veux garder ton ancien nom



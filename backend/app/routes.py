"""from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from main import db  # Import de la connexion MongoDB

# Définir un routeur
router = APIRouter()

# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Définition et entraînement du modèle
model = IsolationForest(random_state=42)
model.fit(data)

# Schéma pour recevoir les données capteurs
class SensorData(BaseModel):
    temperature: float
    humidity: float

# Route test
@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

# Route de prédiction avec insertion MongoDB
@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    # Insérer dans MongoDB
    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }


from motor.motor_asyncio import AsyncIOMotorClient

# Connexion MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["iot_dashboard"]
"""
"""
from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from main import db  # Import de la connexion MongoDB

# Définir un routeur
router = APIRouter()

# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Définition et entraînement du modèle
model = IsolationForest(random_state=42)
model.fit(data)

# Schéma pour recevoir les données capteurs
class SensorData(BaseModel):
    temperature: float
    humidity: float

# Route test
@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

# Route de prédiction avec insertion MongoDB
@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    # Insérer dans MongoDB
    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }
"""
"""from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from main import db  # ✅ importe la connexion MongoDB définie dans main.py

# Définir un routeur
router = APIRouter()

# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Définition et entraînement du modèle
model = IsolationForest(random_state=42)
model.fit(data)

# Schéma pour recevoir les données capteurs
class SensorData(BaseModel):
    temperature: float
    humidity: float

# Route test
@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

# Route de prédiction avec insertion MongoDB
@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    # Insérer dans MongoDB
    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }
"""

"""from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from app.db import db   # ✅ on prend la BDD ici, plus besoin de main

router = APIRouter()

# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Modèle ML
model = IsolationForest(random_state=42)
model.fit(data)

class SensorData(BaseModel):
    temperature: float
    humidity: float

@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }"""

"""
from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from app.db import db   # ✅ importe la base depuis db.py

router = APIRouter()

# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Définition et entraînement du modèle
model = IsolationForest(random_state=42)
model.fit(data)

# Schéma pour recevoir les données capteurs
class SensorData(BaseModel):
    temperature: float
    humidity: float

# Route test
@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

# Route de prédiction avec insertion MongoDB
@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    # Insertion dans MongoDB
    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }

"""

from fastapi import HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime, timedelta
import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
import pandas as pd
from sklearn.ensemble import IsolationForest
from app.db import db   # ✅ importe la base depuis db.py

router = APIRouter()

# ================================
# 🚀 Partie Machine Learning
# ================================
# Exemple de données d'entraînement
data = pd.DataFrame([
    {"temperature": 25, "humidity": 60},
    {"temperature": 28, "humidity": 65},
    {"temperature": 22, "humidity": 55}
])

# Définition et entraînement du modèle
model = IsolationForest(random_state=42)
model.fit(data)

# Schéma pour recevoir les données capteurs
class SensorData(BaseModel):
    temperature: float
    humidity: float

# ================================
# ✅ Routes IoT
# ================================
@router.get("/status")
def get_status():
    return {"status": "ok ✅"}

@router.post("/predict")
async def predict(data: SensorData):
    nouvelle_donnee = pd.DataFrame([data.dict()])
    prediction = model.predict(nouvelle_donnee)[0]  # -1 = anomalie, 1 = normal

    # Insertion dans MongoDB
    record = data.dict()
    record["prediction"] = "anomalie" if prediction == -1 else "normal"
    await db.measures.insert_one(record)

    return {
        "input": data.dict(),
        "prediction": "⚠️ Anomalie détectée !" if prediction == -1 else "✅ Donnée normale."
    }

# ================================
# 🔐 Partie Authentification
# ================================
class Token(BaseModel):
    access_token: str
    token_type: str

# Base utilisateurs simulée (⚠️ à remplacer par MongoDB plus tard)
fake_users_db = {
    "test@example.com": {
        "username": "test@example.com",
        "password": "1234"  # en vrai: mot de passe hashé
    }
}

# Secret pour signer le JWT (à garder secret dans un .env)
SECRET_KEY = "mon_secret_super_secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60  # 1h

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or user["password"] != form_data.password:
        raise HTTPException(status_code=401, detail="Identifiants invalides")

    # Création du JWT
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": user["username"],
        "exp": expire
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}

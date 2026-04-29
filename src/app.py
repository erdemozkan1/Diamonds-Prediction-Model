from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse
import pickle
import pandas as pd
from pydantic import BaseModel
from pathlib import Path
from src.logger import predictionLogger
logger = predictionLogger()
app = FastAPI()


@app.get("/", response_class=HTMLResponse) #anasayfa için response ile kullanıcının anasayfaya girince index.html karşılaması
async def root():
    html_path = Path(__file__).parent / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))

with open("DiamondsRegressor.pkl","rb") as f: #model dosyasımı oku ve yükle
    saved_data = pickle.load(f)
    model = saved_data["model"]
    encoders = saved_data["encoders"]

class DiamondFeatures(BaseModel): #özelliklerimi (features) modelden sınıf içinde tutuyoruz
    carat : float
    cut : str
    color : str
    clarity : str
    depth : float
    table : float
    x : float
    y : float
    z : float

@app.post("/predict")
async def predict(features: DiamondFeatures): # post isteği atıyoruz
    try:

        input_data =pd.DataFrame([features.model_dump()])
        for col in ["cut","color","clarity"]:
            input_data[col] = encoders[col].transform(input_data[col]) # kategorik değişkenlerimizi encode ediyoruz(sayısal verilere dönüşüm)

        prediction = model.predict(input_data)
        logger.save_to_csv(features, prediction)

        return {"prediction" : prediction[0]}

    except Exception as e:
        print(e)























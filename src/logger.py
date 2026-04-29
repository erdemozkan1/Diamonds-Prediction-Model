import csv
import os
from datetime import datetime


class predictionLogger:
    def __init__(self,file_name="outputs/prediction_history.csv"):
        self.file_name = file_name
        self._prepare_directory()

    def _prepare_directory(self):
        os.makedirs(os.path.dirname(self.file_name), exist_ok=True)
        if not os.path.exists(self.file_name):
            with open(self.file_name, mode='w', newline='',encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Tarih", "Carat", "Cut", "Color", "Clarity", "Depth", "Table", "X", "Y", "Z", "Tahmin_Fiyat"])

    def save_to_csv(self, data, prediction):  # 2. Fonksiyon (Dosya İşlemi Kriteri)
        try:  # Try-Except Kriteri
            with open(self.file_name, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    data.carat, data.cut, data.color, data.clarity,data.depth,data.table,data.x,data.y,data.z, prediction
                ])
        except Exception as e:
            print(f"Kayıt hatası: {e}")
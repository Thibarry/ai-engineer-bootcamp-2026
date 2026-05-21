# main.py
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import cv2
import numpy as np
from ultralytics import YOLO

# 1. Chargement du modèle IA en mémoire au démarrage du serveur
# On utilise la version 'nano' (n) parfaite pour l'Edge Computing
print("Chargement du modèle YOLO...")
model = YOLO("yolov8n.pt")

app = FastAPI(title="Industrial CV API - Edition 2026")

@app.get("/")
async def root():
    return {"status": "online", "framework": "FastAPI", "ai_model": "YOLOv8n"}

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Le fichier doit être une image.")

    try:
        # Lecture et conversion pour OpenCV
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
             raise HTTPException(status_code=400, detail="Impossible de décoder l'image.")

        # 2. INFÉRENCE IA : On passe l'image au modèle
        # conf=0.5 signifie qu'on ignore les détections dont l'IA est sûre à moins de 50%
        results = model(img, conf=0.5)[0] 
        
        # 3. Extraction structurée des résultats
        detections = []
        for box in results.boxes:
            # On extrait les coordonnées, la confiance et le nom de la classe
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            
            detections.append({
                "label": class_name,
                "confidence": round(confidence, 2),
                "bounding_box": {"x1": x1, "y1": y1, "x2": x2, "y2": y2}
            })

        # 4. On renvoie le verdict structuré
        return JSONResponse(content={
            "status": "success",
            "objects_detected": len(detections),
            "detections": detections
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur interne : {str(e)}")
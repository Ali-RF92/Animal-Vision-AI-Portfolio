# 🐾 Djurklassificering med Maskininlärning

## 📌 Projektbeskrivning

Detta projekt syftar till att utveckla en bildklassificeringsmodell som kan identifiera olika djurarter från bilder. Applikationen består av en maskininlärningsmodell (CNN), ett backend-API (Flask) och ett användarvänligt webbgränssnitt.

Användaren kan ladda upp en bild (eller använda webbkamera i den avancerade versionen), och systemet förutsäger vilken djurart bilden tillhör samt visar ytterligare information.

OBS!
Vi börjar med ett mindre antal klasser (4–6) för att säkerställa bra modellprestanda och hög noggrannhet. Om vi har tillräckligt med tid och teamet är överens kan vi senare utöka projektet till att inkludera alla klasser (upp till 9) samt lägga till NightVision som en avancerad funktion.
---

## 🎯 Mål

* Klassificera djurbilder (t.ex. katt, hund, fågel, häst)
* Bygga en webbapplikation för interaktion
* Utvärdera modellens prestanda med relevanta metrics
* Implementera en utökad funktion för realtidsklassificering via webbkamera

---

## 🧠 Teknologier

Projektet använder följande teknologier:

* **Maskininlärning:** CNN (ResNet / MobileNet)
* **Backend:** Flask (Python)
* **Frontend:** HTML, CSS, JavaScript
* **Bibliotek:** TensorFlow / PyTorch, OpenCV
* **API:** REST API för kommunikation mellan frontend och backend

---

## 🗂️ Projektstruktur
```bash
project/
│
├── app/                    # Core Flask application
│   ├── __init__.py         # App initialization
│   ├── routes.py           # API endpoints (e.g., /predict)
│   ├── services/           # Business logic layer
│   │   └── inference.py    # Load model + prediction logic
│   └── utils/              # Helper functions (preprocessing, etc.)
│       └── exp.txt         # (temporary / experimental file)
│
├── ml/                     # Machine Learning development
│   ├── train.py            # Model training script
│   ├── evaluate.py         # Model evaluation
│   ├── model/              # Saved trained model
│   │   └── model.h5
│   └── notebooks/          # Jupyter notebooks
│       └── Djurfoton.ipynb
│
├── dataset/                # Dataset (NOT pushed to GitHub)
│
├── templates/              # HTML templates (Flask)
│   └── index.html
│
├── static/                 # Static files (CSS, JS, images)
│   ├── css.css
│   ├── js.js
│   ├── assets/
│   └── images/
│
├── tests/                  # Unit / integration tests (optional)
│
├── UI-UX/                  # Design resources (optional)
│
├── config.py               # Configuration (paths, settings)
├── run.py                  # Application entry point
├── requirements.txt        # Dependencies
├── .gitignore
└── README.md
```
---

## ⚙️ Systemarkitektur

```text
User (Browser)
   ↓
HTML (templates/index.html)
   ↓
JavaScript (static/js.js)
   ↓
Flask API (app/routes.py)
   ↓
Inference Logic (app/services/inference.py)
   ↓
ML Model (ml/model/model.h5)
   ↓
Prediction Result
   ↓
Back to Frontend (display result)
```

---

## 📊 Dataset

* Dataset samlas in från öppna källor (t.ex. ImageNet, Kaggle)
* Bilderna är:

  * Förbehandlade (resize, normalisering)
  * Balanserade mellan klasser (för att undvika bias)

---

## 🤖 Modell

* Konvolutionellt neuronnätverk (CNN)
* Transfer Learning används:

  * ResNet50 (huvudval)
  * Alternativ: MobileNet (snabbare inferens)

### Output:

* Klass (t.ex. "cat")
* Confidence score (t.ex. 92%)

---

## 📈 Utvärdering

Modellen utvärderas med:

* Accuracy
* Precision
* Recall
* Confusion Matrix

---

## 🌐 API

### Endpoint:

```http
POST /predict
```

### Input:

* Bild (image file)

### Output:

```json
{
  "label": "cat",
  "confidence": 0.92,
  "info": "A small domesticated carnivorous mammal"
}
```

---

## 💻 Funktioner

### ✅ Basfunktioner

* Ladda upp en bild
* Klassificera djur
* Visa resultat (klass + sannolikhet)

### 🚀 Avancerade funktioner

* Realtidsklassificering via webbkamera
* Förbättrad UI/UX
* Visualisering av resultat

---

## 🧑‍🤝‍🧑 Team & Roller

### 🔬 Maskininlärning

* Modellträning
* Dataset-hantering
* Utvärdering

### 🎨 Frontend

* Design av UI
* Bilduppladdning
* Resultatvisning
* Webbkamera-integration

### 🔗 Backend

* Flask API
* Integration mellan ML och frontend

---

## 📌 Arbetsmetod (Kanban)

Projektet hanteras med Kanban:

* Backlog
* To Do
* In Progress
* Review
* Done

---

## ⚠️ Utmaningar

* Integration mellan ML och backend
* Hantering av bilddata i realtid
* Modellens noggrannhet och generalisering

---

## 🚀 Installation

### 1. Klona repo:

```bash
git clone <repo-url>
cd project
```

### 2. Installera dependencies:

```bash
pip install -r requirements.txt
```

### 3. Starta Flask:

```bash
python app.py
```

---

## 📷 Framtida förbättringar

* Fler djurklasser
* Bättre modell (fine-tuning)
* Deployment (t.ex. cloud)
* Mobilanpassning

---

## 📄 Licens

Detta projekt är utvecklat för utbildningsändamål.

# 🔬 Semiconductor Test Analytics Dashboard

A full-stack data analytics tool simulating real semiconductor 
wafer test workflows — built as a portfolio project targeting 
Test Engineer roles at Intel, Micron, and Infineon Malaysia.

## 🔗 Live Demo
[Dashboard →](https://your-vercel-url.vercel.app)

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Data Simulation | Python + NumPy |
| Analysis | Pandas + SciPy |
| ML Outlier Detection | Scikit-learn (Isolation Forest) |
| Backend API | Flask + Flask-CORS |
| Frontend | React + Recharts |
| Deployment | Vercel |

## 📊 Features
- Wafer yield calculation (pass/fail per chip)
- Cpk process capability analysis
- ML-powered outlier detection (Isolation Forest)
- Interactive wafer map (20×25 die grid)
- Failure distribution by parameter
- REST API serving all analytics as JSON

## 🧠 Semiconductor Concepts Applied
- Parametric test limits (voltage, current, frequency, temperature)
- Yield analysis — industry standard metric
- Cpk — process capability index
- Wafer map — spatial distribution of failures
- Outlier detection — catching anomalous chips before shipping

## ▶️ Run Locally
\`\`\`bash
# Backend
cd backend
pip install -r requirements.txt
python app.py

# Frontend
cd frontend
npm install
npm run dev
\`\`\`
# 🏆 Nobel Laureates - Higher or Lower Game
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![License MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

An interactive *Higher or Lower* game where players guess which scientist/laureate has achieved more Nobel Prizes (or equivalent prestigious awards). The project supports multilingual features (English and Portuguese) and includes an educational gallery.

---

## 🚀 Technologies Used

- **Backend:** Python 3, FastAPI, Uvicorn, Pydantic
- **Frontend:** HTML5, JavaScript (Vanilla ES6+), Tailwind CSS
- **Deployment:** Vercel (Serverless Functions)

---

## 📂 Project Structure

```text
├── api/
│   └── index.py             # FastAPI API Entrypoint (Routes & Static mounts)
├── data/
│   └── nobel_laureates.json # Dataset containing scientists' information
├── public/
│   ├── index.html           # Home page
│   ├── game.html            # Core game page
│   ├── learn.html           # Educational scientists gallery
│   └── static/
│       ├── css/             # Tailwind CSS styles
│       ├── images/          # Scientists profile photos
│       └── js/              # UI interaction scripts (game.js, learn.js, index.js)
├── src/
│   └── engine/
│       └── game.py          # Game logic and dataset processor
├── requirements.txt         # Python dependencies
└── vercel.json              # Vercel Serverless configuration
```

## 🛠️ Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/LAUDEJACK/Nobel-Higher-Lower-
cd "Nobel Higher Lower"
```
2. Set up a virtual environment (Optional, but recommended)
```
python -m venv .venv
#On Windows (PowerShell):
.\.venv\Scripts\Activate
```

3. Install dependencies
```
pip install -r requirements.txt
```
4. Run the development server
```
uvicorn api.index:app --reload
```
Open your browser and navigate to http://127.0.0.1:8000
```

👤 Author
Developed with ❤️ by Laudejack


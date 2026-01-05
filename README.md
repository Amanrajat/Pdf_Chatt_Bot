AI Resume Tailoring Chatbot

An AI-powered chatbot application built using Django, Django REST Framework, and React that allows users to:

Chat like ChatGPT

Upload or paste resumes

Paste job descriptions

Generate ATS-optimized tailored resumes

Download resumes in PDF / DOCX / TXT format

🚀 Features

💬 ChatGPT-style chat interface

📄 Resume upload (PDF / DOCX) or manual paste

📝 Job description input

🤖 AI-based resume tailoring using LLM

📥 Resume download (PDF, DOCX, TXT)

🧩 Modular & scalable architecture

🔌 LLM-agnostic (OpenAI / Gemini / Claude / Local LLM)

🛠️ Tech Stack
Backend

Python

Django

Django REST Framework (DRF)

PyMuPDF (PDF parsing)

python-docx

ReportLab (PDF generation)

Frontend

React (Vite)

Fetch API

Plain CSS

📂 Project Structure
backend/
│── manage.py
│
│── config/
│   ├── settings.py
│   ├── urls.py
│
│── resume_bot/
│   ├── views.py
│   ├── serializers.py
│   ├── llm_service.py
│   ├── resume_parser.py
│   ├── resume_generator.py
│   ├── urls.py
│
│── media/
│   ├── uploads/
│   ├── outputs/

frontend/
│── src/
│   ├── App.jsx
│   ├── Chat.jsx
│   ├── api.js
│   ├── main.jsx
│   ├── index.css

⚙️ Installation & Setup
1️⃣ Clone Repository
git clone <repository-url>
cd project-folder

🔧 Backend Setup (Django)
2️⃣ Create Virtual Environment
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install django djangorestframework pymupdf python-docx reportlab django-cors-headers

4️⃣ Run Backend Server
cd backend
python manage.py runserver


Backend runs at:

http://127.0.0.1:8000

🎨 Frontend Setup (React)
5️⃣ Install Dependencies
cd frontend
npm install

6️⃣ Start Frontend
npm run dev


Frontend runs at:

http://localhost:5173

🔗 API Endpoints
Method	Endpoint	Description
POST	/api/chat/	Normal chat
POST	/api/upload-resume/	Upload or paste resume
POST	/api/tailor-resume/	Generate tailored resume
GET	/media/outputs/<file>	Download resume
🧪 How to Test Using UI
✅ Chat

Type message in chat box

Click Send

Bot responds like ChatGPT

✅ Resume Upload

Upload PDF/DOCX or

Paste resume text

Click Load Resume

✅ Job Description

Paste job description in textarea

✅ Generate Resume

Click Generate Tailored Resume

Download link appears

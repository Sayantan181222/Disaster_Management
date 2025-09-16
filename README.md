# IRIDM Disaster Management Assistant

[![Made with Flask](https://img.shields.io/badge/Made%20with-Flask-blue)](https://flask.palletsprojects.com/)  
[![Frontend HTML/CSS/JS](https://img.shields.io/badge/Frontend-HTML%2FCSS%2FJS-orange)]  
[![LangChain](https://img.shields.io/badge/AI-LangChain-brightgreen)]  
[![Status](https://img.shields.io/badge/Status-Working%20Beta-success)]  
[![License](https://img.shields.io/badge/License-MIT-informational)]  

> A powerful real-time Disaster Management Planning Assistant developed for **IRIDM Bangalore**, powered by **Groq LLM**, **LangChain**, **FAISS**, and an elegant responsive UI.

---

## Live Preview

**Coming Soon!** A hosted link will be added once deployment is complete.

---

## Features

| Feature | Description |
|---|---|
| AI-Powered Chat | Vector search + Groq LLM chatbot for IRIDM policies |
| Interactive Maps | Leaflet-based real-time maps showing fire stations, hospitals, police |
| Damage Tracker | Local record-keeping for structural, IT, casualty, recovery data |
| Emergency Controls | Emergency contacts, hazard zones, drills, awareness launches |

---

## Quick Start (Local Setup)

### Backend (Flask + LangChain + Groq)


# Create virtual environment
python -m venv venv
source venv/bin/activate     # On Windows use: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variable
echo "GROQ_API_KEY=your-key-here" > .env

# Run server
python app_chatbot.py

---

## Project Structure

IRIDM_DM_Assistant/
├ static/
│  ├ images/
│  └ icons/
├ templates/
│  └ index.html
├ index.html
├ style.css
├ app_chatbot.py        # Flask + LangChain backend
├ app.js                # Frontend logic for damage logging, maps, modals
├ faiss_index.faiss
├ faiss_index.pkl
└ README.md

## Frontend

Just open index.html in a browser. It uses:
	•	Bootstrap 5
	•	Leaflet.js
	•	Font Awesome

## Architecture

User Query 
   ↓ Frontend JS 
   ↓ /api/query (POST) 
   ↓ Flask (app_chatbot.py) 
   ↓ LangChain Agent
     ↙        ↘
  FAISS        Groq LLM (fallback)
     ↘        ↙
  Best Match Answer + Sources
     ↓
  Response to User

  ## Use Cases
  
	•	Real-time fire / hazard zone awareness
	•	Disaster Management training for campus / institutions
	•	Structured recovery & casualty logging
	•	Instant policy answers via AI agent

⸻

## Future Improvements
	•	Real-time sensor integration
	•	Export data to Excel / PDF
	•	Admin dashboard with analytics
	•	Indoor evacuation guidance

# Bangalore Pincode Explorer

A full-stack web application to explore Bangalore pincodes and areas.

## Live Demo
https://bangalore-pincode-explorer.onrender.com

## Features
- Search by pincode → Get area name
- Search by area name → Get pincode
- REST API support

## Tech Stack
- Backend: Python Flask
- Database: SQLite
- Frontend: HTML, CSS, JavaScript

## API Endpoints
- `/api/search?pincode=560017` → Returns area
- `/api/search?area=Indiranagar` → Returns pincode

## Run Locally
```bash
git clone https://github.com/Mokshitha151106/bangalore-pincode-explorer
cd bangalore-pincode-explorer
pip install -r requirements.txt
python app.py

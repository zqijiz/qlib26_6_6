# Qlib Web UI

This directory contains the source code for the Web UI of Qlib. It features a modern Single-Page Application (SPA) frontend built with Vue 3 and Vite, and a backend powered by FastAPI.

## Prerequisites

- Node.js (for frontend)
- Python 3.8+ (for backend)

## Backend Setup (FastAPI)

1. Navigate to the backend directory:
   ```bash
   cd web_ui/backend
   ```
2. Install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
   The backend API will be available at `http://localhost:8000`.

## Frontend Setup (Vue 3 + Vite)

1. Navigate to the frontend directory:
   ```bash
   cd web_ui/frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   The frontend UI will typically be available at `http://localhost:5173`.

## Usage

1. Start both the backend and frontend servers as described above.
2. Open your browser and navigate to the frontend URL.
3. You will see a dashboard where you can enter a YAML configuration for Qlib.
4. Click "Run Task" to submit the configuration to the backend, which will parse it and initiate a mock task process.

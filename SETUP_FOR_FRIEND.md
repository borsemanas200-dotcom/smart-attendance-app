# Local Setup Instructions

Welcome to the Smart Attendance App! 

Follow these instructions to run the application on your computer.

## 1. Prerequisites
You will need the following installed:
- **Node.js (LTS version)**: for the frontend. [Download here](https://nodejs.org/).
- **Python (3.9+)**: for the backend. [Download here](https://www.python.org/downloads/). 
  *(Important: Make sure to check the box "Add Python to PATH" during installation).*

## 2. Setup the Project
Open a terminal (or Command Prompt) inside this project folder and run the following commands.

### Setup Backend:
```bash
cd backend
pip install -r requirements.txt
cd ..
```

### Setup Frontend:
```bash
cd frontend
npm install
cd ..
```

## 3. Run the Project
Once the installation is complete, simply double-click the `start_app.bat` file located in the main project folder.

- Two terminal windows will open to start the Next.js frontend and the FastAPI backend.
- Wait about 30 seconds for everything to load.
- Open your browser and go to: **http://localhost:3000**

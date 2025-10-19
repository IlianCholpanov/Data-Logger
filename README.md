# 🧠 Sensor Data Logger

Python project that simulates reading data from sensors (temperature, pressure, and humidity), logs them into a CSV file, and analyzes the results using Pandas and Matplotlib.

---

## 📁 Project Structure
```
PythonProject/
│
├── src/
│ ├── sensor.py # Simulates sensor readings
│ ├── logger.py # Logs data to CSV
│ ├── analyzer.py # Analyzes and plots the logged data
│ └── main.py # Main script to run the whole workflow
│
├── tests/
│ ├── test_sensor.py
│ ├── test_logger.py
│ ├── test_analyzer.py
│ └── test_main_workflow.py
│
├── data/ # Folder for generated CSV files
├── setup.py # Package configuration
├── requirements.txt # Python dependencies
└── README.md # Project documentation
```
---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
  git clone https://github.com/<your-username>/sensor-data-logger.git
  cd sensor-data-logger
```

### 2️⃣Create a virtual environment (recommended)
```bash
  python -m venv .venv
```

 Activate it:
Windows PowerShell
```bash
  .\.venv\Scripts\Activate
```

macOS/Linux
```bash
  source .venv/bin/activate
```

### 3️⃣ Install dependencies

### If you have a requirements.txt:
```bash
    pip install -r requirements.txt
```

### Or, if using setup.py (editable mode):
```bash
    pip install -e .
```

### ▶️ Running the Project

From the project root, run:

```bash
  python src/main.py
```

### 🧪Run all tests:
```bash
  pytest -v
```
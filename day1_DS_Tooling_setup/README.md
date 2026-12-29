# Data Science Tooling Environment Setup

## Project Description
This project demonstrates the setup of a Python environment for Data Science development. It includes the installation and verification of essential Data Science libraries.

## Technologies Used
- Python
- NumPy
- Pandas
- SciPy
- Scikit-learn
- Visual Studio Code

## Project Structure
```text
DS-Tooling-Setup/
├── venv/
├── main.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DS-Tooling-Setup
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install required libraries
```bash
python -m pip install -r requirements.txt
```

### 5. Run the Python program
```bash
python main.py
```

## Verification
The program verifies the installation of NumPy, Pandas, SciPy, and Scikit-learn by importing the libraries, displaying their versions, creating a sample dataset, and calculating the average marks.

## Conclusion
The Python Data Science environment was successfully configured and tested.
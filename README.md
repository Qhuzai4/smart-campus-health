# Smart Campus Health — Student Health Monitoring & Early Detection System

A machine learning web application designed to analyze student health and lifestyle indicators for proactive early health risk detection on campus.

## Overview

Smart Campus Health leverages supervised machine learning models to evaluate student lifestyle metrics—such as sleep duration and study hours—and provide real-time health risk assessments through an interactive web interface.

## Key Features

- **Interactive Health Assessment:** Clean web form allowing users to input daily health and lifestyle indicators.
- **Predictive Risk Detection:** Evaluates input metrics using trained **Random Forest** and **Logistic Regression** classification models.
- **Real-Time Results & Visualization:** Displays immediate risk predictions and key insights to support timely campus health intervention.

## Tech Stack

- **Language:** Python 3.x
- **Data Processing & ML:** Pandas, NumPy, Scikit-Learn
- **Frontend & Deployment:** Streamlit

## Getting Started

### Prerequisites

- Python 3.8 or higher
- `pip` package manager

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<smart-campus-health-repo>.git
   cd <smart-campus-health-repo>
   ```

2. **Create and activate a virtual environment (optional):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Launch the Streamlit web app locally:

```bash
streamlit run app.py
```

*(Replace `app.py` with your main Streamlit entry file if named differently.)*

## Project Structure

```text
├── data/               # Dataset files (if included)
├── models/             # Saved/serialized ML models (.pkl / .joblib)
├── notebooks/          # Exploratory data analysis & model training notebooks
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Author

- **Mohd Nur Qhuzairey Bin Ruslan** — [GitHub Profile](https://github.com/<your-username>)

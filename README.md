# ☁️ Cloud Infrastructure Data Analytics

A Python-based project for cloud infrastructure monitoring, cost analytics, anomaly detection, forecasting, and optimization recommendations.

## 📌 Project Overview

This project analyzes synthetic cloud infrastructure data to understand resource utilization, monitor infrastructure costs, identify unusual usage patterns, and generate cost optimization recommendations.

## 🚀 Features

* Cloud Infrastructure Dataset Generation
* Data Preprocessing
* SQLite Database Integration
* Infrastructure Cost Analytics
* CPU and Memory Utilization Analysis
* Anomaly Detection using Isolation Forest
* Cost Forecasting using Linear Regression
* Rule-Based Optimization Recommendations
* Interactive Streamlit Dashboard
* CSV Data Export
* PDF Report Generation

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Streamlit
* SQLite
* ReportLab
* Git & GitHub

## 📊 Dataset

The project uses a synthetically generated dataset containing 720 infrastructure records.

Services include:

* Amazon EC2
* Amazon S3
* Amazon RDS
* AWS Lambda
* Amazon CloudFront

Regions include:

* us-east-1
* ap-south-1
* eu-west-1

**Note:** The dataset is synthetic and intended for academic analysis and demonstration.

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/batchugowtham/Cloud-Infrastructure-Data-Analytics.git
```

Navigate to the project folder:

```bash
cd Cloud-Infrastructure-Data-Analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit reportlab
```

## ▶️ Run the Project

Start the Streamlit dashboard:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## 📁 Project Structure

```text
Cloud-Infrastructure-Data-Analytics/
│
├── data/
├── database/
├── outputs/
├── reports/
├── tests/
├── generate_data.py
├── preprocess.py
├── database.py
├── analytics.py
├── anomaly_detection.py
├── forecasting.py
├── recommendations.py
├── app.py
├── .gitignore
└── README.md
```

## 👨‍💻 Author

**Batchu Gowtham**

Computer Science and Engineering (IoT) Student

GitHub: https://github.com/batchugowtham

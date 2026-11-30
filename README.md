# ☁️ Cloud Infrastructure Data Analytics

A Python-based cloud infrastructure analytics dashboard for resource monitoring, cost analysis, anomaly detection, forecasting, and infrastructure optimization recommendations.

## 🌐 Live Demo

🚀 **Access the Live Dashboard:**

[Cloud Infrastructure Data Analytics – Live Dashboard](https://cloud-infrastructure-data-analytics.streamlit.app/)

Explore interactive cloud infrastructure analytics, resource utilization, cost monitoring, anomaly detection, forecasting, and optimization recommendations.

## 📌 Project Overview

Cloud Infrastructure Data Analytics is a Python-based data analytics project designed to analyze cloud infrastructure metrics and visualize resource utilization and infrastructure costs through an interactive dashboard.

The project generates a synthetic cloud infrastructure dataset and applies data preprocessing, analytical techniques, anomaly detection, forecasting, and rule-based recommendations to provide insights into infrastructure performance and spending.

## 🚀 Features

* 📊 Interactive Cloud Infrastructure Dashboard
* ☁️ Synthetic Infrastructure Dataset Generation
* 🧹 Data Preprocessing and Cleaning
* 🗄️ SQLite Database Integration
* 💰 Infrastructure Cost Analytics
* 📈 CPU and Memory Utilization Analysis
* 🚨 Anomaly Detection using Isolation Forest
* 🔮 Cost Forecasting using Linear Regression
* 💡 Infrastructure Optimization Recommendations
* 🎛️ Interactive Dashboard Filters
* 📥 CSV Data Export
* 📄 PDF Report Generation

## 📸 Dashboard Preview

### 1. Infrastructure Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### 2. Cost Analytics

![Cost Analytics](screenshots/cost_analytics.png)

### 3. Resource Utilization

![Resource Utilization](screenshots/resource_utilization.png)

### 4. Anomaly Detection

![Anomaly Detection](screenshots/anomaly_detection.png)

### 5. Cost Forecasting

![Cost Forecasting](screenshots/cost_forecast.png)

### 6. Cost Forecasting – Additional View

![Cost Forecasting Additional View](screenshots/cost_forecast.png%20\(2\).png)

### 7. Optimization Recommendations

![Optimization Recommendations](screenshots/optimization_recommendations.png)

### 8. Infrastructure Data

![Infrastructure Data](screenshots/infrastructure_data.png)

### 9. PDF Report

![PDF Report](screenshots/pdf_report.png)

## 📊 Dataset

The project uses a synthetically generated dataset containing **720 infrastructure records**.

### Cloud Services

* Amazon EC2
* Amazon S3
* Amazon RDS
* AWS Lambda
* Amazon CloudFront

### Regions

* `us-east-1`
* `ap-south-1`
* `eu-west-1`

### Metrics Analyzed

* CPU Utilization
* Memory Utilization
* Storage Usage
* Network Usage
* Request Counts
* Uptime
* Infrastructure Costs

> **Note:** This project uses synthetic data for academic, analytical, and demonstration purposes. It does not represent actual cloud provider infrastructure monitoring or billing data.

## 🛠️ Technologies Used

| Technology   | Purpose                        |
| ------------ | ------------------------------ |
| Python       | Core development and analytics |
| Pandas       | Data processing and analysis   |
| NumPy        | Numerical computation          |
| Matplotlib   | Data visualization             |
| Seaborn      | Statistical visualization      |
| Scikit-learn | Machine learning and analytics |
| Streamlit    | Interactive dashboard          |
| SQLite       | Database management            |
| ReportLab    | PDF report generation          |
| Git          | Version control                |
| GitHub       | Project hosting                |

## 🧠 Analytics Modules

### 💰 Cost Analytics

Analyzes infrastructure costs across different cloud services and regions.

### 📈 Resource Utilization Analysis

Visualizes CPU and memory utilization to understand infrastructure usage patterns.

### 🚨 Anomaly Detection

Uses the Isolation Forest algorithm to identify unusual infrastructure usage patterns.

### 🔮 Cost Forecasting

Uses Linear Regression to generate an illustrative infrastructure cost forecast.

### 💡 Optimization Recommendations

Generates rule-based suggestions using infrastructure utilization and analytical metrics.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/batchugowtham/Cloud-Infrastructure-Data-Analytics.git
```

### 2. Navigate to the Project Directory

```bash
cd Cloud-Infrastructure-Data-Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Dashboard Locally

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

After execution, open the local URL displayed in the terminal to access the dashboard.

## 📁 Project Structure

```text
Cloud-Infrastructure-Data-Analytics/
│
├── data/
│   ├── cloud_infrastructure.csv
│   └── cleaned_infrastructure.csv
│
├── database/
│   └── infrastructure.db
│
├── outputs/
│   ├── analytics/
│   ├── anomalies/
│   ├── forecasts/
│   └── recommendations/
│
├── reports/
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── cost_analytics.png
│   ├── resource_utilization.png
│   ├── anomaly_detection.png
│   ├── cost_forecast.png
│   ├── cost_forecast.png (2).png
│   ├── optimization_recommendations.png
│   ├── infrastructure_data.png
│   └── pdf_report.png
│
├── tests/
│
├── generate_data.py
├── preprocess.py
├── database.py
├── analytics.py
├── anomaly_detection.py
├── forecasting.py
├── recommendations.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🎯 Project Objectives

* Analyze cloud infrastructure resource utilization.
* Understand infrastructure cost distribution.
* Visualize CPU and memory utilization.
* Detect unusual infrastructure usage patterns.
* Forecast infrastructure costs.
* Generate infrastructure optimization suggestions.
* Develop an interactive analytics dashboard.
* Generate downloadable analytics reports.

## 👨‍💻 Author

**Batchu Gowtham**

Computer Science and Engineering (IoT) Student

GitHub: [@batchugowtham](https://github.com/batchugowtham)

## 🔗 Project Links

* **Live Dashboard:** https://cloud-infrastructure-data-analytics.streamlit.app/
* **GitHub Repository:** https://github.com/batchugowtham/Cloud-Infrastructure-Data-Analytics

---

⭐ If you find this project interesting, feel free to explore the repository!


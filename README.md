# 🚢 Maritime Operations & Crew Analytics Platform

Enterprise-Scale Maritime Business Intelligence & Operational Analytics System built using **Python, SQL, SQLite, Pandas, Plotly, Streamlit, and Jupyter Notebooks**.

This project simulates a real-world maritime operations environment where fleet managers, operational analysts, maintenance teams, and decision-makers monitor and analyze vessel performance, crew operations, maintenance activities, incidents, and training records through a centralized analytics platform.

---

# 📌 Project Overview

The Maritime Operations & Crew Analytics Platform is a full-stack analytics project designed to demonstrate:

- Data Engineering
- Relational Database Design
- Enterprise Data Analytics
- Business Intelligence Dashboards
- SQL-Based Reporting
- Interactive Data Visualization
- Operational KPI Monitoring
- End-to-End Analytics Workflow

The project follows a complete analytics pipeline starting from **synthetic dataset generation** to **interactive dashboard deployment**.

---

# 🎯 Project Objectives

The main objectives of this project are:

- Build a realistic enterprise maritime operations database
- Simulate large-scale maritime operational datasets
- Perform data cleaning and validation
- Create SQL-driven business analytics
- Build operational KPI dashboards
- Develop an interactive analytics interface using Streamlit
- Demonstrate real-world data engineering and BI skills

---

# 🛠️ Technology Stack

## Programming & Analytics

- Python
- SQL
- SQLite
- Pandas
- NumPy

## Visualization & Dashboard

- Plotly
- Streamlit
- Matplotlib

## Database & Modeling

- SQLite
- Graphviz
- ER Diagram Design

## Development Environment

- Jupyter Notebook
- VS Code
- Git & GitHub

---

# 🗂️ Project Structure

```text
maritime-operations-analytics-platform/
│
├── dashboard/
│   └── App.py
│
├── data/
│   └── validated/
│
├── database/
│   └── maritime_operations.db
│
├── docs/
│   ├── maritime_er_diagram.png
│   └── output.png
│
├── notebooks/
│   ├── 01_dataset_creation.ipynb
│   ├── 02_dataset_augmentation.ipynb
│   ├── 03_dataset_validation.ipynb
│   ├── 04_database_setup.ipynb
│   ├── 05_sql_analytics.ipynb
│   └── 06_dashboard_visualization.ipynb
│
├── outputs/
│
├── .gitignore
└── README.md
```

---

# 🗄️ Database Design

The platform uses a normalized relational database structure designed to simulate enterprise maritime operational systems.

## Core Tables

### Ships
Stores vessel information including:
- Ship ID
- Ship Name
- Operational Region
- Maintenance Risk
- Operational Status

### Crew Members
Stores crew workforce data:
- Crew Roles
- Certification Levels
- Salary Information
- Experience Levels
- Contract Types

### Crew Assignments
Tracks assignment history between crew and vessels.

### Operational Metrics
Stores operational KPIs:
- Operational Efficiency
- Fuel Consumption
- Delay Hours
- CO2 Emissions

### Maintenance Logs
Stores maintenance records:
- Maintenance Costs
- Downtime
- Maintenance Categories
- Repair History

### Incident Reports
Stores operational incidents:
- Incident Severity
- Incident Types
- Incident Status

### Training Records
Tracks workforce training:
- Training Scores
- Training Completion
- Training Categories

---

# 📈 Data Engineering Workflow

The project was developed using a structured data engineering workflow.

---

## 1️⃣ Dataset Creation

Synthetic enterprise-scale datasets were generated using Python and Faker libraries.

### Features:
- Realistic maritime ship names
- Operational regions
- Crew workforce simulation
- Maintenance activity generation
- Incident simulation
- KPI generation

### Tools Used:
- Faker
- Pandas
- NumPy

---

## 2️⃣ Dataset Augmentation

Datasets were expanded to simulate large enterprise environments.

### Final Dataset Scale

| Dataset | Approximate Records |
|---|---|
| Ships | 10,000 |
| Crew Members | 50,000 |
| Crew Assignments | 100,000 |
| Training Records | 120,000 |
| Maintenance Logs | 150,000 |
| Incident Reports | 75,000 |
| Operational Metrics | 250,000 |

---

## 3️⃣ Dataset Validation

Validation pipelines were implemented to ensure data quality.

### Validation Checks

- Missing Value Detection
- Duplicate Detection
- Primary Key Validation
- Foreign Key Integrity
- Referential Integrity
- Data Type Consistency
- Date Range Validation

---

## 4️⃣ Database Setup

Validated datasets were integrated into SQLite relational databases.

### Database Features

- Normalized schema
- Foreign key relationships
- SQL analytics support
- Enterprise-style structure

---

## 5️⃣ SQL Analytics

Complex analytical SQL queries were written to generate business intelligence insights.

### SQL Analytics Included

- Ship operational rankings
- Maintenance cost analytics
- Crew workforce summaries
- Incident analytics
- Training performance analysis
- KPI aggregation
- Operational trend analysis

---

## 6️⃣ Dashboard Development

An interactive business intelligence dashboard was built using Streamlit and Plotly.

---

# 📊 Dashboard Features

The dashboard provides enterprise-style operational analytics and business intelligence reporting.

---

# 🚢 Operational Analytics

### Features

- Top Performing Ships
- Operational Efficiency Tracking
- Regional Delay Analysis
- Fuel Consumption Monitoring
- CO2 Emission Analytics

### Visualizations

- Bar Charts
- Scatter Plots
- KPI Cards
- Interactive Filters

---

# 🔧 Maintenance Analytics

### Features

- Maintenance Cost Monitoring
- Downtime Analysis
- Risk-Based Maintenance Tracking
- Maintenance Distribution Insights

### Visualizations

- Cost Analysis Charts
- Maintenance Risk Pie Charts
- Downtime Scatter Analysis

---

# 👨‍✈️ Crew Analytics

### Features

- Crew Workforce Distribution
- Salary vs Experience Analysis
- Certification-Level Insights
- Contract Type Distribution

### Visualizations

- Workforce Distribution Charts
- Bubble Charts
- Interactive Analytics

---

# ⚠️ Incident & Training Analytics

### Features

- Incident Severity Monitoring
- Incident Type Analysis
- Training Performance Analytics
- Training Completion Insights

### Visualizations

- Incident Frequency Charts
- Training Score Analytics
- Operational Risk Monitoring

---

# 🖼️ ER Diagram

## Maritime Operations Database ERD

![ER Diagram](docs/maritime_er_diagram.png)

---

# 📸 Dashboard Preview

## Interactive Maritime Analytics Dashboard

![Dashboard](docs/output.png)

---

# ▶️ Running the Project

---

# 1️⃣ Clone Repository

```bash
git clone https://github.com/mahinvishnukb/maritime-operations-analytics-platform.git
```

---

# 2️⃣ Navigate to Project

```bash
cd maritime-operations-analytics-platform
```

---

# 3️⃣ Install Dependencies

```bash
pip install pandas numpy matplotlib plotly streamlit faker graphviz
```

---

# 4️⃣ Run Streamlit Dashboard

```bash
streamlit run dashboard/App.py
```

---

# 📌 Key Business Intelligence KPIs

The platform tracks multiple enterprise operational KPIs including:

| KPI | Description |
|---|---|
| Operational Efficiency | Ship performance efficiency |
| Fuel Consumption | Fuel utilization tracking |
| Delay Hours | Operational delay monitoring |
| CO2 Emissions | Environmental analytics |
| Maintenance Cost | Maintenance expenditure |
| Downtime | Ship downtime tracking |
| Incident Severity | Risk monitoring |
| Crew Experience | Workforce capability analysis |
| Training Performance | Workforce development analytics |

---

# 🧠 Skills Demonstrated

This project demonstrates practical skills in:

- Data Engineering
- SQL Analytics
- Database Design
- Data Validation
- ETL Workflows
- Business Intelligence
- Dashboard Development
- Interactive Visualization
- Enterprise Analytics
- Data Modeling
- Operational Reporting

---

# 💼 Portfolio Value

This project is designed as a portfolio-level enterprise analytics system suitable for showcasing skills related to:

- Data Analyst Roles
- Business Intelligence Roles
- Data Engineering Roles
- SQL Developer Roles
- Analytics Engineering
- Operations Analytics
- Dashboard Development

---

# 🚀 Future Improvements

Potential future enhancements include:

- PostgreSQL Migration
- Real-Time Data Streaming
- Predictive Maintenance Models
- Machine Learning Integration
- Cloud Deployment
- Authentication System
- REST API Integration
- Role-Based Access Control
- Real-Time Operational Monitoring

---

# 👨‍💻 Author

## Mahin Vishnu K B

Master of Applied Computer Science  
St. Francis Xavier University

### GitHub
https://github.com/mahinvishnukb

### LinkedIn
(Add your LinkedIn profile here)

---

# ⭐ Project Status

## Completed ✅

Enterprise Maritime Operations & Crew Analytics Platform successfully developed with:

- End-to-End Analytics Workflow
- Enterprise Database Design
- SQL Analytics
- Interactive Dashboard
- Business Intelligence Reporting
- GitHub Deployment
- Portfolio Integration

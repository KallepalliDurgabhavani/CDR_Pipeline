# 📊 Hadoop-Based Batch Analytics Pipeline for Call Detail Records (CDR)

## 🚀 Overview
This project implements a production-style batch analytics pipeline using Apache Spark (Hadoop ecosystem) to process large-scale telecom Call Detail Records (CDR).

The system simulates real-world telecom workloads such as billing, fraud detection, and network analytics.

---

## 🧱 Architecture

CDR Data → Spark Processing → Aggregation → Output + Manifest

---

## ⚙️ Tech Stack
- Apache Spark
- Hadoop (HDFS simulation)
- Docker & Docker Compose
- Python (PySpark)
- Shell Scripting

---

## 📂 Dataset Schema

| Column | Type |
|-------|------|
| caller_id | String |
| receiver_id | String |
| duration_sec | Integer |
| tower_id | String |
| timestamp | String |
| call_type | String |
| charge_amount | Float |

---

## 📊 Features Implemented

### 1️⃣ Top Callers by Spend
- Identifies top 100 users by total spend

### 2️⃣ Tower Utilization Heatmap
- Calls per tower per hour

### 3️⃣ Anomaly Detection
- Detects calls > 3 standard deviations from user mean

### 4️⃣ Revenue Reconciliation
- Total revenue calculation

---

## ⚡ Data Generation
- Generates **2M+ records**
- Includes **data skew (10% whale caller)**

---

## ▶️ How to Run

### Step 1: Start Services
```bash
docker-compose up --build"# CDR_Pipeline" 

# 🚀 Mini Data Pipeline Project - Beginner's Guide

Welcome! This guide will teach you how to build a complete data pipeline with step-by-step explanations.

## 📚 What You'll Learn

This mini project covers:
1. **Data Ingestion** - Reading CSV files
2. **Data Transformation** - Cleaning and processing data
3. **Data Validation** - Checking data quality
4. **Data Analysis** - Creating insights from data
5. **Databases** - PostgreSQL for structured data
6. **Docker** - Containerizing your applications
7. **PySpark** - Distributed data processing (optional)

---

## 📋 Project Overview

**Scenario:** You work for an online store and need to process customer orders.

**Data Flow:**
```
Raw CSV Files → Ingest → Transform → Validate → Analyze → Store in Database
```

---

## 🎯 Step-by-Step Learning Path

### **Step 1: Understand the Data** ⚙️
- Look at the CSV files in `/data/` folder
- Understand what each column means
- Identify data issues (missing values, duplicates, etc.)

### **Step 2: Data Ingestion** 📥
- Read CSV files using Python `pandas` library
- Connect to databases (PostgreSQL/MongoDB)
- Insert raw data into databases

### **Step 3: Data Transformation** 🔄
- Clean the data (remove nulls, duplicates)
- Create new useful columns
- Join multiple data sources
- Format dates and numbers correctly

### **Step 4: Data Validation** ✅
- Check if data quality is good
- Verify no unexpected values
- Ensure data integrity

### **Step 5: Data Analysis** 📊
- Answer business questions
- Create reports and summaries
- Find patterns in the data

### **Step 6: Database & SQL** 🗄️
- Learn SQL queries to retrieve data
- Understand schemas and relationships
- Query analyzed data

### **Step 7: Docker & Containerization** 🐳
- Package everything in containers
- Run databases in Docker
- Deploy your pipeline

---

## 🛠️ Tools Used

| Tool | Purpose | Why? |
|------|---------|------|
| **Python** | Main programming language | Easy to learn, great for data |
| **Pandas** | Data manipulation | Powerful for cleaning/transforming data |
| **PostgreSQL** | Main database | Reliable, structured data storage |
| **MongoDB** | Document database | Flexible, good for semi-structured data |
| **Docker** | Containerization | Ensure consistent environments |
| **PySpark** | Big data processing | Handle large datasets efficiently |

---

## 📁 Project Structure

```
mini-project-beginner/
├── data/                    # Raw CSV files
│   ├── customers.csv
│   ├── orders.csv
│   └── products.csv
├── scripts/                 # Python scripts
│   ├── 01_ingest.py        # Load CSV into database
│   ├── 02_transform.py     # Clean and process data
│   ├── 03_validate.py      # Check data quality
│   └── 04_analyze.py       # Generate insights
├── sql/                     # Database setup
│   ├── postgres_schema.sql
│   └── sample_queries.sql
├── docker/                  # Container setup
│   ├── Dockerfile
│   └── docker-compose.yml
├── config/                  # Configuration files
│   └── config.py
└── BEGINNER_GUIDE.md       # This file!
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Docker (for containerization)
- PostgreSQL (or use Docker)

### Installation

1. **Install Python packages:**
```bash
pip install pandas psycopg2 sqlalchemy
```

2. **Run scripts in order:**
```bash
python scripts/01_ingest.py        # Step 1: Load data
python scripts/02_transform.py     # Step 2: Clean data
python scripts/03_validate.py      # Step 3: Validate quality
python scripts/04_analyze.py       # Step 4: Analyze results
```

3. **View results in database:**
```bash
python -m scripts.04_analyze     # Shows analysis
```

---

## 💡 Key Concepts

### **CSV Files**
- **What:** Comma-Separated Values (plain text files)
- **Why:** Simple, portable, human-readable
- **Example:** 
```
customer_id,name,email
1,John,john@email.com
2,Jane,jane@email.com
```

### **Pandas DataFrames**
- **What:** 2D table in Python (like Excel)
- **Why:** Easy to work with tabular data
- **Example:**
```python
import pandas as pd
df = pd.read_csv('customers.csv')  # Read CSV
print(df.head())                    # Show first 5 rows
```

### **Database Tables**
- **What:** Structured data storage
- **Why:** Permanent storage, fast queries
- **Relationships:** Tables can reference each other (Orders → Customers)

### **SQL Queries**
- **What:** Commands to retrieve/modify database data
- **Why:** Filter, join, and aggregate large datasets
- **Example:**
```sql
SELECT customer_id, COUNT(*) as order_count
FROM orders
GROUP BY customer_id;
```

### **Docker Containers**
- **What:** Isolated application environments
- **Why:** Same setup everywhere (dev, testing, production)
- **Benefit:** "Works on my machine" → "Works everywhere"

---

## 📖 Learning Resources

For each concept, we include **comments in the code** explaining:
- What the code does
- Why we use this approach
- How to modify it for your needs

---

## ❓ Common Questions

**Q: Do I need to know SQL to start?**
A: No! We cover basics step-by-step.

**Q: Why both PostgreSQL and MongoDB?**
A: Different tools for different jobs. PostgreSQL for structured data, MongoDB for flexibility.

**Q: What if I don't have Docker installed?**
A: Many scripts work without it. Docker is optional for advanced lessons.

**Q: How long does this take?**
A: 2-4 hours for complete understanding, 30 minutes for quick run.

---

## 🎓 Next Steps After This Mini Project

1. **Expand the dataset** - Add more records, more tables
2. **Add more transformations** - Complex business logic
3. **Schedule with Airflow** - Automate pipeline runs
4. **Add logging** - Track pipeline execution
5. **Implement DQ checks** - Advanced data quality
6. **Deploy to cloud** - AWS, Azure, GCP
7. **Use PySpark** - Handle bigger data

---

## 📞 Troubleshooting

**Database connection fails?**
- Ensure PostgreSQL is running
- Check config.py for correct credentials
- Try using Docker: `docker-compose up -d`

**Module not found errors?**
- Run: `pip install -r requirements.txt`

**Data not displaying?**
- Ensure scripts run in order (01 → 02 → 03 → 04)

---

## 🎉 Ready to Start?

Begin with [Step 1: Understanding Your Data](#step-1-understand-the-data)

Happy Learning! 🚀

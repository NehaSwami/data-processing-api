# 📊 Data Processing REST API (FastAPI + Pandas)

A high-performance REST API built using **FastAPI** for bulk data ingestion, transformation, and retrieval.  
Designed to handle large datasets efficiently with asynchronous processing and optimized data handling using **Pandas**.

---

## 🚀 Features

- 📥 Upload CSV files for processing  
- 🔄 Data cleaning and transformation using Pandas  
- ⚡ Asynchronous processing for large datasets  
- ✅ Input validation using Pydantic  
- ❌ Robust error handling  
- 📊 Retrieve processed data via API  
- 📄 Auto-generated API documentation (Swagger UI)

---

## 🛠️ Tech Stack

- Python  
- FastAPI  
- Pandas  
- Uvicorn  
- Pydantic  

---

## 📂 Project Structure
data-processing-api/
│
├── app/
│ ├── main.py # Entry point
│ ├── routes.py # API endpoints
│ ├── services.py # Data processing logic
│ ├── models.py # Request validation
│
├── data/ # Uploaded CSV files
├── requirements.txt
└── README.md

---

## 🧠 Key Functionalities

- Removes rows with missing critical fields  
- Fills missing values using statistical methods  
- Supports column-based transformations  
- Efficient handling of large datasets using asynchronous execution  

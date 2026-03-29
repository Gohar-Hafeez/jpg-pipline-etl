# 🚀 Automated Image ETL & Enrichment Pipeline

## 📌 Project Overview
This project is an automated end-to-end Data Engineering pipeline built in Python. It extracts unstructured image data from a live API, downloads the physical assets, and processes them to extract valuable metadata (file size, dimensions, color mode) before loading the clean data into a structured CSV database.

## 🛠️ Tech Stack & Libraries
* **Python 3.x** (Core Scripting)
* **Requests:** For API calls and binary data extraction.
* **Pandas:** For data transformation and CSV generation.
* **Pillow (PIL):** For image processing and metadata extraction (X-Raying images).
* **OS Module:** For file system manipulation and directory management.

## ⚙️ How It Works (The Pipeline)
1. **Extract:** Hits the `Picsum API` to fetch raw JSON data of images.
2. **Transform (Clean):** Filters out unnecessary columns using Pandas, keeping only essential data (`id`, `author`, `download_url`).
3. **Load (Download):** Iterates through the clean data and downloads high-resolution images to a local `my_images` directory.
4. **Enrich:** Scans the downloaded physical files, extracts metadata (Size in KB, Width, Height, Color Mode), and compiles a final `final_database.csv`.

## 💡 Key Learnings
This project demonstrates practical knowledge of:
* REST API integration.
* Automated File I/O operations.
* Data cleaning and formatting with Pandas.
* Version Control (Git/GitHub) and ignoring data files (`.gitignore`).
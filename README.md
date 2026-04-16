# 🚨 AI Log Analyzer (SOC Tool)

A real-time AI-powered Security Operations Center (SOC) dashboard that monitors system logs, detects anomalies, classifies cyber threats, and visualizes alerts with severity levels and timeline analytics.

---

## 🔍 Overview

This project simulates a **modern SOC system** by ingesting system-level logs (Windows Event Logs), applying machine learning for anomaly detection, and presenting insights through an interactive dashboard.

It helps identify suspicious activities such as:
- Failed login attempts
- Unusual login times
- Anomalous behavior patterns

---

## ⚙️ Features

- 🔄 **Real-time Log Monitoring**
- 🤖 **AI-based Anomaly Detection**
- 🚨 **Attack Classification (Rule + ML)**
- 🔴 **Severity Levels (High / Medium / Low)**
- 📊 **Interactive Dashboard (Streamlit)**
- 📈 **Attack Timeline Visualization**
- 🗂 **Alert History Tracking**
- ⚡ **Auto-refreshing UI**

---

## 🧠 Tech Stack

| Layer        | Technology |
|-------------|-----------|
| Backend      | Flask, Python |
| Frontend     | Streamlit |
| Data         | Pandas |
| Visualization| Matplotlib |
| ML Model     | Isolation Forest |
| Logs Source  | Windows Event Logs |

---

## 🏗️ Project Structure


ai-log-analyzer-soc/
│
├── backend/
│ ├── app.py # Flask API + log monitoring
│ ├── model.py # ML anomaly detection
│
├── frontend/
│ ├── app.py # Streamlit dashboard
│
├── README.md
├── .gitignore


---

## 🚀 How to Run

### 🔹 1. Clone the Repository

```bash
git clone https://github.com/charith-kumar/ai-log-analyzer-soc.git
cd ai-log-analyzer-soc
🔹 2. Install Dependencies
pip install flask streamlit pandas matplotlib scikit-learn pywin32
🔹 3. Run Backend (IMPORTANT: Run as Administrator)
cd backend
python app.py
🔹 4. Run Frontend
cd frontend
streamlit run app.py
📊 Dashboard Features
🔴 High / 🟠 Medium / 🟢 Low alert classification
📈 Real-time attack timeline
📋 Detailed alert table
📊 Login activity graphs
🌐 Suspicious IP tracking
⚠️ Important Notes
Backend must be run with Administrator privileges to access Windows Security logs.
Dashboard auto-refreshes every few seconds.
System uses simulated IP values (unknown) due to Windows log limitations.
🧠 Future Improvements
Extract real IP addresses from logs
Add email alert system
Deploy on cloud (AWS / Render)
Add authentication system
Integrate with SIEM tools (Splunk / ELK)
👨‍💻 Author

Charith Kumar
📧 2310030337@klh.edu.in

🔗 GitHub: https://github.com/charith-kumar

⭐ If you like this project

Give it a ⭐ on GitHub to support!


---

# 🔥 WHAT THIS README DOES

This README makes your project look:

- Professional  
- Industry-relevant  
- Easy to understand  
- Resume-ready  

---

# 🚀 NEXT STEP (VERY IMPORTANT)

Now that your GitHub is ready, say:

👉 **“give resume project description”**

That’s what actually helps you get:
👉 internships / placements 🚀
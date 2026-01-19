🔐 CIRA – Cyber Intelligent Risk Assessment for IIoT
📌 Project Overview

CIRA (Cyber Intelligent Risk Assessment) is a machine-learning-based cybersecurity framework designed to dynamically assess cyber risks in Industrial Internet of Things (IIoT) environments.

The system integrates:

Machine Learning–based threat detection

Dynamic risk scoring using asset criticality and impact

Real-time cyber-attack simulation

Automated alerts and mitigation recommendations

Interactive Streamlit dashboard

This project demonstrates how intelligent risk assessment can overcome the limitations of traditional static cybersecurity approaches.

🎯 Objectives

Detect cyber threats in IIoT environments using Machine Learning

Identify anomalies and known attacks

Dynamically calculate cyber risk levels (LOW / MEDIUM / HIGH)

Simulate real-time cyber-attacks without physical devices

Provide proactive alerts and mitigation strategies

🧠 Key Features

✅ Supervised & Unsupervised ML Models

✅ Dynamic Risk Scoring Engine (CIRA Core)

✅ Real-Time IIoT Cyber Simulation

✅ DoS & Ransomware Attack Phases

✅ Automated Security Alerts

✅ Mitigation Recommendations

✅ Model Performance Evaluation

✅ Interactive Streamlit Dashboard

🏗️ System Architecture
IIoT Dataset (CSV)
        ↓
Data Preprocessing & Feature Scaling
        ↓
Machine Learning Models
  ├── Isolation Forest (Anomaly Detection)
  └── Random Forest (Attack Classification)
        ↓
CIRA Risk Engine
        ↓
Risk Scoring & Alerts
        ↓
Streamlit Dashboard (Visualization)

🧪 Technologies Used

Programming Language: Python

Framework: Streamlit

Machine Learning: Scikit-learn

Data Processing: Pandas, NumPy

Visualization: Matplotlib

Environment: Localhost (Offline-First)

📁 Project Structure
CIRA2/
│
├── app.py              # Main Streamlit application
├── preprocess.py       # Data preprocessing & scaling
├── model.py            # Machine learning models
├── risk_engine.py      # Dynamic risk scoring engine
├── generate_data.py    # Synthetic dataset generator (optional)
├── README.md           # Project documentation
└── data/
    └── iiot_data.csv   # IIoT dataset

⚙️ Installation & Setup
1️⃣ Clone or Download the Project
git clone <project-repository-url>
cd CIRA2

2️⃣ Install Dependencies
pip install streamlit pandas numpy scikit-learn matplotlib

3️⃣ (Optional) Generate Dataset
python generate_data.py

4️⃣ Run the Application
streamlit run app.py

▶️ How to Use the Application

Launch the Streamlit app

Upload an IIoT CSV dataset

(Optional) Enable Real-Time Simulation from the sidebar

View:

Risk assessment results

Cyber alerts

Attack phases

Risk trends over time

Model performance metrics

📊 Risk Assessment Methodology

The cyber risk score is calculated using:

Risk Score = Threat Probability × Asset Criticality × Impact

Risk Levels:

LOW: Minimal cyber threat

MEDIUM: Potential security concern

HIGH: Critical cyber risk requiring immediate action

🛡️ Real-Time Simulation

The real-time simulation module:

Injects synthetic cyber events

Simulates DoS and Ransomware attacks

Demonstrates continuous risk adaptation

Eliminates the need for real industrial hardware

📈 Model Performance

Uses Random Forest for supervised attack detection

Isolation Forest for anomaly detection

Displays classification accuracy and confusion matrix

Accuracy varies based on data realism and noise (expected in cybersecurity systems)

⚠️ Important Note on Accuracy

In cybersecurity, 100% accuracy is neither realistic nor desirable.
The project prioritizes continuous risk assessment, adaptability, and explainability over raw accuracy.

🔮 Future Enhancements

Integration with real IIoT sensors

Deep learning–based threat detection

Automated incident response actions

Compliance mapping with industrial security standards

Cloud and edge deployment support

🎓 Academic Relevance

This project is suitable for:

B.Tech / B.E. Capstone Projects

Cybersecurity & Data Science portfolios

Industrial cybersecurity research demonstrations

🏁 Conclusion

The CIRA framework provides an intelligent, adaptive, and scalable approach to cybersecurity risk assessment in IIoT environments. By combining machine learning, real-time simulation, and dynamic risk evaluation, the system moves beyond traditional static security models.

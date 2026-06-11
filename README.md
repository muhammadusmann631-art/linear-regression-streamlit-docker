# linear-regression-streamlit-docker
# End-to-End Linear Regression Deployment with Streamlit & Docker

Welcome to the **Linear Regression Deployment** repository! This project demonstrates a complete production-grade Machine Learning workflow—from training a predictive linear regression model to building an interactive web interface and containerizing the entire application for cloud or local deployment.

---

## 🏗️ Project Architecture Workflow
The application follows a standard continuous deployment architecture:
1. **Machine Learning Model:** Trained Linear Regression model saved as a serialized file (`.pkl`).
2. **Web Interface:** Interactive frontend built using Streamlit to accept user inputs and display predictions in real-time.
3. **Containerization:** Packaged completely inside a lightweight Docker container to run consistently on any OS or machine.

---

## 🚀 Key Features
* **Predictive Performance:** Clean training pipeline for a Linear Regression model with metric evaluations (R², MSE).
* **Interactive UI:** Streamlit web application for real-time inference/prediction based on dynamic user input features.
* **Production Ready:** Dockerized setup ensuring zero environment or dependency conflicts across different operating systems.
* **Model Serialization:** Uses Joblib/Pickle for saving and loading the trained model efficiently.

---

## 🛠️ Tech Stack Used
* **Machine Learning:** Python, Scikit-Learn, Pandas, NumPy
* **Web Frontend:** Streamlit
* **DevOps / Deployment:** Docker, Docker Compose (Optional)

---

## 📂 Repository Structure
```text
├── model/
│   ├── train_model.py       # Script to clean data, train, and evaluate the ML model
│   └── linear_model.pkl     # Saved/serialized trained model weights
├── app.py                   # Streamlit web application interface script
├── Dockerfile               # Configurations to containerize the application
├── requirements.txt         # Project packages and dependencies
└── README.md                # Project documentation

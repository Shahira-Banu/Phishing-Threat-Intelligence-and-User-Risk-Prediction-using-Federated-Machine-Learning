# Phishing-Threat-Intelligence-and-User-Risk-Prediction-using-Federated-Machine-Learning
Developed FedPhishLLM, a privacy-preserving phishing detection system using Federated Learning and multimodal LLMs. Enables decentralized training without sharing sensitive data and provides explainable outputs like brand and intent detection. Achieved 95% accuracy and supports multilingual, scalable, real-world deployment.
Overview

FedPhishLLM is a privacy-preserving phishing detection framework that integrates Federated Learning (FL) with Multimodal Large Language Models (LLMs). It detects phishing attacks using both textual and visual features while ensuring that user data remains decentralized and secure. The system also provides explainable outputs such as brand impersonation detection and attacker intent.

✨ Key Features
🔐 Privacy-Preserving: No raw data sharing using Federated Learning
🧠 Multimodal Analysis: Detects phishing using text and images
💡 Explainable AI: Identifies phishing reasons, brand & intent
🌍 Multilingual Support: Works across diverse user environments
⚡ High Performance: ~95% Accuracy, Precision & F1-score, 96% Recall
🛡️ Robust Security: Resistant to adversarial phishing attacks
🛠️ Tech Stack
Language: Python
ML/DL Frameworks: PyTorch / TensorFlow
Federated Learning: Flower / TensorFlow Federated
LLMs: Transformers (Multimodal Models)
Libraries: Scikit-learn, OpenCV
⚙️ Installation
# Clone the repository
git clone https://github.com/your-username/FedPhishLLM.git

# Navigate into the folder
cd FedPhishLLM

# Install dependencies
pip install -r requirements.txt
▶️ Usage
# Train the model using Federated Learning
python train.py

# Evaluate the model
python evaluate.py

# Run the demo/application
python app.py
📊 Results
Accuracy: 95%
Precision: 95%
Recall: 96%
F1-Score: 95%

✔ Outperforms traditional ML/DL phishing detection models
✔ Handles multilingual phishing scenarios
✔ Effective against adversarial and evasive attacks

🔍 Example

Input: Suspicious email with fake bank logo
Output: Phishing Detected
Brand Identified: Bank Name
Intent: Credential Theft
Confidence: High

🌱 Future Work
Browser extension for real-time phishing detection
Mobile application integration
Enhanced adversarial defense mechanisms
Larger multilingual dataset support
👩‍💻 Author

Shahira Banu
Cybersecurity Enthusiast | AI/ML

📜 License

This project is for academic and research purposes.

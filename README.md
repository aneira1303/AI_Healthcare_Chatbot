# 🏥 AI Healthcare Chatbot

An AI-powered Healthcare Chatbot built using **Python, Streamlit, Groq LLM, and Internet Search**. The application allows users to ask healthcare-related questions, upload medical reports for AI-powered analysis, and receive simplified explanations of medical information.

> **Disclaimer:** This application is for educational and informational purposes only. It is **not** a substitute for professional medical advice, diagnosis, or treatment.

---

# 📌 Features

- 🤖 AI-powered Healthcare Chatbot
- 🌐 Internet Search for Healthcare Information
- 📄 Medical PDF Report Analysis
- 🩺 Symptom Information
- 💊 Medicine Information
- 📋 Medical Report Summary
- 🔍 Highlights Abnormal Values
- 🥗 Diet & Lifestyle Recommendations
- 💬 ChatGPT-style Chat Interface
- 🎨 Modern Healthcare UI
- 📱 Responsive Design

---

# 📂 Project Structure

```text
AI_Healthcare_Chatbot/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── prompts.py
│
├── services/
│   ├── __init__.py
│   ├── healthcare_service.py
│   ├── internet_search.py
│   ├── llm_service.py
│   └── pdf_service.py
│
├── utils/
│   ├── __init__.py
│   └── validators.py
│
├── uploads/
│
└── assets/
    ├── logo.png
    └── style.css
```

---

# 🚀 Technologies Used

- Python 3.11+
- Streamlit
- Groq LLM
- DuckDuckGo Search
- PyMuPDF
- HTML & CSS
- python-dotenv

---

# 📦 Installation

## Clone the Repository

```bash
git clone https://github.com/yourusername/AI_Healthcare_Chatbot.git
```

```bash
cd AI_Healthcare_Chatbot
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file.

```env
GROQ_API_KEY=your_groq_api_key
```

---

# ▶ Run the Project

```bash
streamlit run app.py
```

The application will open at:

```
http://localhost:8501
```

---

# 💬 Sample Questions

## General Health

- What is diabetes?
- What causes high blood pressure?
- What are the symptoms of dengue?
- How can I reduce fever?
- Explain asthma.

## Medicines

- What is paracetamol used for?
- Side effects of ibuprofen.
- Can antibiotics treat viral infections?

## Diet

- Best foods for diabetes.
- Foods rich in iron.
- Healthy diet for hypertension.

## Lifestyle

- Tips for weight loss.
- How to improve immunity?
- Daily exercise recommendations.

---

# 📄 PDF Medical Report Analysis

Users can upload reports such as:

- CBC Report
- Blood Test
- MRI Report
- CT Scan Report
- X-Ray Report
- Lipid Profile
- Thyroid Report
- Kidney Function Test
- Liver Function Test

The AI provides:

- Report Summary
- Abnormal Values
- Possible Health Conditions
- Diet Recommendations
- Lifestyle Recommendations
- Medical Advice

---

# 🔄 Workflow

```
User

↓

Ask Question / Upload PDF

↓

Internet Search

↓

Groq AI

↓

Healthcare Response

↓

Display Result
```

---

# 🖼 Application Screens

- Home Page
- AI Chat Interface
- PDF Upload
- AI Report Analysis
- Chat History
- Sidebar

---

# 📌 Advantages

- Easy to use
- AI-powered responses
- Modern interface
- Internet-assisted answers
- PDF medical report analysis
- Educational explanations

---

# ⚠ Limitations

- Requires internet connection
- AI responses may not always be accurate
- Cannot diagnose diseases
- Not a replacement for professional medical advice
- Image-based reports require OCR support

---

# 🔮 Future Enhancements

- 🎤 Voice Assistant
- 🖼 Medical Image Analysis
- 🧠 OCR Support
- 💊 Medicine Recommendation
- 📈 BMI Calculator
- ❤️ Heart Disease Prediction
- 🩸 Diabetes Prediction
- 🏥 Nearby Hospital Finder
- 🔐 User Authentication
- 💾 Database Integration
- 🌙 Dark Mode
- 📥 Download AI Analysis as PDF

---

# 📸 Demo

Add screenshots here.

```
assets/screenshots/

home.png

chat.png

pdf_upload.png

report_analysis.png
```

---

# 🧪 Testing

Example Questions

```
What are the symptoms of malaria?

What is hypertension?

How can I improve immunity?

Explain my blood report.

Analyze my CBC report.
```

---

# 📚 Requirements

```
streamlit
groq
python-dotenv
duckduckgo-search
PyMuPDF
requests
```

Install

```bash
pip install -r requirements.txt
```

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a new branch

```
git checkout -b feature-name
```

3. Commit changes

```
git commit -m "Added new feature"
```

4. Push

```
git push origin feature-name
```

5. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👩‍💻 Author

**Aneira Patricio**

M.Sc. Computer Science

AI | Machine Learning | Large Language Models | Python | Streamlit

---

# ⭐ If you like this project

Please consider giving the repository a ⭐ on GitHub.
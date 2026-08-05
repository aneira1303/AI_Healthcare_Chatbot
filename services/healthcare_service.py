from services.internet_search import search_web
from services.llm_service import ask_llm
from config.prompts import SYSTEM_PROMPT


# ---------------------------------------------------
# Healthcare Chat
# ---------------------------------------------------

def get_healthcare_answer(question):

    internet_result = search_web(question)

    prompt = f"""
{SYSTEM_PROMPT}

Use the following internet search results to answer the user's healthcare question.

Internet Search Results:
{internet_result}

Question:
{question}

Instructions:
- Answer in simple English.
- Use bullet points.
- Mention possible causes.
- Suggest home care if appropriate.
- Mention warning signs.
- Recommend consulting a doctor if necessary.
- Do NOT give a final medical diagnosis.

Finish with:

⚠ This information is for educational purposes only and is not medical advice.
"""

    answer = ask_llm(prompt)

    return answer, internet_result


# ---------------------------------------------------
# PDF Medical Report Analysis
# ---------------------------------------------------

def analyze_medical_report(report_text):

    prompt = f"""
You are an experienced healthcare assistant.

Analyze the following medical report.

Medical Report:

{report_text}

Explain in simple English.

Give the answer in this format:

## 📋 Summary

## 🔴 Abnormal Values

## 🩺 Possible Conditions

## 🥗 Diet Recommendations

## 🏃 Lifestyle Recommendations

## 💊 Medical Advice

## ⚠ Disclaimer

Mention clearly that this is not a medical diagnosis.
"""

    return ask_llm(prompt)
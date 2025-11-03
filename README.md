# 🤖 Saketh's Chatbot

An intelligent AI chatbot built using **Streamlit**, **LangChain**, and **Groq’s Llama 3.1 model**.  
This chatbot provides natural, human-like conversations right in your browser — simple, fast, and secure.

---

## 🌟 Features

- 🧠 Powered by **Groq Llama 3.1 (8B Instant)** for lightning-fast responses  
- 🧩 Modular architecture with separate chatbot logic  
- 🔒 API key security using `.env` (never exposed in code)  
- 🎨 Clean Streamlit UI for smooth chatting experience  
- ⚙️ Easy to customize for your own LLM or additional features  

---

## 🚀 Run the Chatbot Locally (All Steps)

Follow these steps to set up and run the chatbot 👇

```bash
# 1️⃣ Clone this repository
git clone https://github.com/SakethVarma720/Saketh_ChatBot.git
cd Saketh_ChatBot

# 2️⃣ Create a virtual environment
python -m venv venv

# 3️⃣ Activate the environment
# For Windows:
venv\Scripts\activate
# For macOS/Linux:
# source venv/bin/activate

# 4️⃣ Install dependencies
pip install -r requirements.txt

# 5️⃣ Create a .env file and add your Groq API key
# (In the project root folder, create a new file named `.env` and add this line)
GROQ_API_KEY=your_actual_groq_api_key_here

# 6️⃣ Run the chatbot
streamlit run app.py

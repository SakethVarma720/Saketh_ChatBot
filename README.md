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

After running the last command, open the local URL shown (something like http://localhost:8501) in your browser 🚀

🧩 Project Structure
Saketh_ChatBot/
│
├── app.py                # Streamlit UI for the chatbot
├── chatbot_logic.py      # LLM logic and response generation
├── requirements.txt      # Project dependencies
├── .env                  # API key (excluded from Git)
├── .gitignore            # Files to ignore in Git
└── README.md             # Project documentation

⚙️ Technologies Used
| Component              | Technology                  |
| ---------------------- | --------------------------- |
| Frontend               | Streamlit                   |
| Backend                | Python                      |
| AI Model               | Groq Llama 3.1 (8B Instant) |
| Framework              | LangChain                   |
| Environment Management | python-dotenv               |
| Version Control        | Git + GitHub                |

💡 Future Enhancements
🗣️ Add voice input and output (speech-to-text + text-to-speech)
🧮 Add memory and context persistence across chats
📈 Add analytics dashboard with user interaction stats
🌐 Deploy on Streamlit Cloud or Hugging Face Spaces

🪪 Author
👤 Saketh Varma
📧 sakethsriramvarma123@gmail.com
🌐 


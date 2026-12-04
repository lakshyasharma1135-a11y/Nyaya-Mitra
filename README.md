⚖️ Nyaya Mitra – Legal Awareness & Lawyer Discovery Platform

Nyaya Mitra is a Python-based web application designed to improve legal awareness and help citizens discover lawyers through a simple and accessible interface.

The project uses Streamlit and SQLite to provide user registration, lawyer discovery, profile management and an optional AI-powered legal-awareness assistant.

🚀 Key Features

- Citizen Module: Registration, login and access to legal guidance.
- Lawyer Module: Lawyer registration and profile submission.
- Admin Module: Administrator account and lawyer profile approval.
- Lawyer Discovery: Search approved lawyers by State, District, Tehsil and specialization.
- AI Assistant: Optional Gemini-powered legal-awareness assistant.
- Language Support: Language selection for the interface and AI responses.
- Database: Automatic SQLite database initialization.

🛠️ Technology Stack

Technology| Purpose
Python| Backend programming
Streamlit| Web application interface
SQLite| Database management
Pandas| Data handling
Gemini API| Optional AI assistant
Git & GitHub| Version control

📁 Project Structure

Nyaya-Mitra/
│
├── app.py
├── auth.py
├── database.py
├── ai_chat.py
├── requirements.txt
├── README.md
├── LICENSE.txt
└── .gitignore

⚙️ Installation & Setup

1. Clone the repository

git clone https://github.com/lakshyasharma1135-a11y/Nyaya-Mitra.git
cd Nyaya-Mitra

2. Create a virtual environment

python -m venv .venv

3. Activate the environment (Windows)

.venv\Scripts\activate

4. Install dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt

5. Configure administrator credentials

Run these commands in PowerShell before starting the application:

$env:NYAYA_ADMIN_EMAIL="your-admin-email"
$env:NYAYA_ADMIN_PASSWORD="your-strong-password"
$env:NYAYA_ADMIN_NAME="Nyaya Mitra Admin"

Use your own credentials. Never publish passwords or API keys.

6. Run the application

streamlit run app.py

The application will open in your browser.

🔐 Security

- Passwords are stored using salted PBKDF2-HMAC hashing.
- Administrator credentials are configured through environment variables.
- Keep passwords and API keys private.
- Local database files should not be committed to the public repository.

🎯 Project Objectives

- Improve public awareness of legal services.
- Make lawyer discovery easier for citizens.
- Provide a simple digital platform for lawyer registration and approval.
- Explore the use of AI in legal awareness.

🔮 Future Enhancements

- Cloud deployment.
- Improved user dashboard.
- Advanced lawyer search.
- More language support.
- Enhanced AI assistance.
- Automated testing and CI/CD integration.

👨‍💻 Developer

Lakshya Sharma

MCA Student | Aspiring Cloud & DevOps Engineer

- GitHub: https://github.com/lakshyasharma1135-a11y
- LinkedIn: https://www.linkedin.com/in/lakshya-sharma-384b15423/

---

⭐ If you find this project interesting, feel free to explore the repository.

Built with Python, Streamlit and SQLite.

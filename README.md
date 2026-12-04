# Nyaya Mitra

A Streamlit + SQLite starter project for legal awareness and lawyer discovery.

## Features

- Citizen and lawyer registration/login
- Administrator account bootstrapped from environment variables
- Passwords stored using salted PBKDF2-HMAC (not plain text)
- Lawyer profile submission and administrator approval
- Public search of approved lawyer profiles by State, District, Tehsil and specialization
- Optional Gemini-powered legal-awareness assistant
- Language selector for the interface and AI response language
- SQLite database created automatically on first run

## Requirements

- Python 3.10 or newer
- Internet connection only if you want to use the optional Gemini assistant

## Setup on Windows

1. Extract the ZIP.
2. Open the project folder in VS Code or Command Prompt.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Set administrator credentials in the same terminal before starting Streamlit:

   ```powershell
   $env:NYAYA_ADMIN_EMAIL="admin@example.com"
   $env:NYAYA_ADMIN_PASSWORD="Choose-A-Strong-Password-123"
   $env:NYAYA_ADMIN_NAME="Nyaya Mitra Admin"
   ```

6. Start the app:

   ```powershell
   streamlit run app.py
   ```

The administrator account is created on first launch if the email does not already exist. Keep the admin password private. If you change it in the terminal after the account has been created, that alone will not update the existing database account.

## Optional Gemini AI setup

1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Replace the placeholder with your own Gemini API key.
3. Restart Streamlit.

Do not share the key or commit `secrets.toml` to GitHub. The AI feature is optional; the rest of the app works without it.

## Default workflow

- Register a Citizen account to search approved lawyer profiles and use the legal-awareness assistant.
- Register a Lawyer account, complete the profile, and wait for administrator review.
- Sign in with the administrator credentials configured above to approve or reject lawyer profiles.

## Important limitations

- This is a learning/demo starter project, not a production legal-services platform.
- Lawyer details are user-submitted and must be independently verified. Approval in this app is not proof of professional standing.
- No payment gateway is integrated. The project does not collect payments or claim revenue.
- Add HTTPS, rate limiting, account recovery, audit logs, privacy notices, secure deployment secrets, backups, and a security review before public deployment.
- Do not store sensitive case documents or personal legal details in this starter app.
- AI responses are informational only and may be incomplete or outdated. They are not legal advice.

## Database

SQLite database file `nyaya_mitra.db` is created in the project folder at first launch. Back it up safely. It is excluded from Git by `.gitignore`.

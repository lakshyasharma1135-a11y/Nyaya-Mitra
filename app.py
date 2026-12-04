import streamlit as st
from database import init_db, create_user, authenticate_user, get_user, update_lawyer_profile, get_lawyer_profile, search_lawyers, get_dashboard_stats, list_users, review_lawyer, get_pending_lawyers
from auth import hash_password, validate_password
from ai_chat import ask_legal_assistant

st.set_page_config(page_title="Nyaya Mitra", page_icon="⚖️", layout="wide")
init_db()

LANGUAGES = ["English", "हिन्दी", "Hinglish", "বাংলা", "தமிழ்", "తెలుగు", "मराठी", "ગુજરાતી", "ಕನ್ನಡ", "മലയാളം", "ਪੰਜਾਬੀ"]
COPY = {
    "English": {"tagline": "Legal awareness and lawyer discovery platform", "login": "Login", "register": "Create account", "email": "Email", "password": "Password", "name": "Full name", "role": "Account type", "citizen": "Citizen", "lawyer": "Lawyer", "logout": "Logout"},
    "हिन्दी": {"tagline": "कानूनी जागरूकता और वकील खोजने का प्लेटफ़ॉर्म", "login": "लॉगिन", "register": "खाता बनाएँ", "email": "ईमेल", "password": "पासवर्ड", "name": "पूरा नाम", "role": "खाते का प्रकार", "citizen": "नागरिक", "lawyer": "वकील", "logout": "लॉगआउट"},
    "Hinglish": {"tagline": "Legal awareness aur lawyer search karne ka platform", "login": "Login", "register": "Account banao", "email": "Email", "password": "Password", "name": "Full name", "role": "Account type", "citizen": "Citizen", "lawyer": "Lawyer", "logout": "Logout"},
}
def tr(key):
    return COPY.get(st.session_state.get("language", "English"), COPY["English"]).get(key, COPY["English"].get(key, key))

st.session_state.setdefault("language", "English")
with st.sidebar:
    st.title("⚖️ Nyaya Mitra")
    st.selectbox("Language / भाषा", LANGUAGES, key="language")
    st.caption(tr("tagline"))
    st.divider()
    if st.session_state.get("logged_in"):
        user = st.session_state["user"]
        st.write(f"**{user['name']}**")
        st.caption(user["role"].title())
        if st.button(tr("logout"), use_container_width=True):
            for key in ("logged_in", "user"):
                st.session_state.pop(key, None)
            st.rerun()
    st.caption("For legal awareness only. Not a substitute for a qualified lawyer.")

st.title("⚖️ Nyaya Mitra")
st.caption(tr("tagline"))

if not st.session_state.get("logged_in"):
    login_tab, register_tab = st.tabs([tr("login"), tr("register")])
    with login_tab:
        with st.form("login_form"):
            email = st.text_input(tr("email"))
            password = st.text_input(tr("password"), type="password")
            submitted = st.form_submit_button(tr("login"), use_container_width=True)
        if submitted:
            user = authenticate_user(email.strip().lower(), password)
            if user:
                st.session_state["logged_in"] = True
                st.session_state["user"] = user
                st.rerun()
            else:
                st.error("Invalid email or password.")
    with register_tab:
        with st.form("register_form"):
            name = st.text_input(tr("name"))
            email = st.text_input(tr("email"), key="reg_email")
            password = st.text_input(tr("password"), type="password", key="reg_password")
            role_label = st.selectbox(tr("role"), [tr("citizen"), tr("lawyer")])
            role = "citizen" if role_label == tr("citizen") else "lawyer"
            submitted = st.form_submit_button(tr("register"), use_container_width=True)
        if submitted:
            valid, message = validate_password(password)
            if not name.strip() or not email.strip() or "@" not in email:
                st.error("Enter a valid name and email address.")
            elif not valid:
                st.error(message)
            else:
                try:
                    create_user(name.strip(), email.strip().lower(), password, role)
                    st.success("Account created. You can now log in.")
                    if role == "lawyer":
                        st.info("Lawyer profiles remain hidden from public search until reviewed by an administrator.")
                except ValueError as exc:
                    st.error(str(exc))
    st.stop()

user = st.session_state["user"]
role = user["role"]

if role == "admin":
    st.header("Administrator Dashboard")
    stats = get_dashboard_stats()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total users", stats["users"])
    c2.metric("Lawyer accounts", stats["lawyers"])
    c3.metric("Citizen accounts", stats["citizens"])
    st.subheader("Lawyer verification requests")
    pending = get_pending_lawyers()
    if not pending:
        st.info("No pending lawyer profiles.")
    else:
        for lawyer in pending:
            with st.container(border=True):
                st.write(f"**{lawyer['name']}** · {lawyer['email']}")
                st.write(f"{lawyer['specialization'] or 'Specialization not added'} | {lawyer['district'] or 'District not added'}, {lawyer['state'] or 'State not added'}")
                a, b = st.columns(2)
                if a.button("Approve", key=f"approve_{lawyer['user_id']}"):
                    review_lawyer(lawyer["user_id"], "approved")
                    st.rerun()
                if b.button("Reject", key=f"reject_{lawyer['user_id']}"):
                    review_lawyer(lawyer["user_id"], "rejected")
                    st.rerun()
    st.subheader("Registered users")
    users = list_users()
    if users:
        st.dataframe(users, use_container_width=True, hide_index=True)
elif role == "lawyer":
    st.header("Lawyer Dashboard")
    profile = get_lawyer_profile(user["id"])
    with st.form("lawyer_profile"):
        phone = st.text_input("Public contact number", value=profile.get("phone", ""))
        state = st.text_input("State", value=profile.get("state", ""))
        district = st.text_input("District", value=profile.get("district", ""))
        tehsil = st.text_input("Tehsil", value=profile.get("tehsil", ""))
        specialization = st.text_input("Specialization", value=profile.get("specialization", ""))
        experience = st.number_input("Years of experience", min_value=0, max_value=70, value=int(profile.get("experience", 0)))
        bar_id = st.text_input("Bar Council enrolment number (optional)", value=profile.get("bar_id", ""))
        submitted = st.form_submit_button("Save profile")
    if submitted:
        update_lawyer_profile(user["id"], phone, state, district, tehsil, specialization, experience, bar_id)
        st.success("Profile saved. It may need administrator approval before appearing in public search.")
    st.info(f"Profile status: **{profile.get('status', 'pending').title()}**")
    st.caption("Only publish contact details that you consent to make public.")
else:
    st.header("Citizen Dashboard")
    st.subheader("Find a lawyer")
    c1, c2, c3 = st.columns(3)
    state = c1.text_input("State")
    district = c2.text_input("District")
    tehsil = c3.text_input("Tehsil")
    specialization = st.text_input("Specialization (optional)")
    if st.button("Search lawyers", use_container_width=True):
        results = search_lawyers(state, district, tehsil, specialization)
        if not results:
            st.info("No approved lawyer profiles matched your search.")
        for lawyer in results:
            with st.container(border=True):
                st.write(f"**{lawyer['name']}**")
                st.write(f"{lawyer['specialization'] or 'General'} · {lawyer['experience']} years' experience")
                st.write(f"{lawyer['tehsil']}, {lawyer['district']}, {lawyer['state']}")
                if lawyer["phone"]:
                    st.write(f"Public contact: {lawyer['phone']}")
                if lawyer["bar_id"]:
                    st.caption(f"Enrolment number: {lawyer['bar_id']}")
    st.divider()
    st.subheader("AI Legal Awareness Assistant")
    st.caption("Ask general legal-awareness questions. Do not enter sensitive personal information.")
    question = st.text_area("Your question", height=110)
    if st.button("Ask assistant"):
        if question.strip():
            with st.spinner("Preparing an informational response..."):
                answer = ask_legal_assistant(question.strip(), st.session_state["language"])
            st.markdown(answer)
        else:
            st.warning("Please enter a question.")

st.divider()
st.caption("Nyaya Mitra is an educational legal-awareness platform. AI responses may be incomplete or outdated and are not legal advice. For a case-specific decision, consult a qualified lawyer or the appropriate legal services authority.")

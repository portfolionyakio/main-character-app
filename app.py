
import random
import sqlite3
from datetime import date, datetime
from pathlib import Path

import streamlit as st

# -------------------- APP CONFIGURATION --------------------

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "main_character.db"
UPLOAD_DIR = APP_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="Main Character",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- STYLING --------------------


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

/* ==========================================
   MAIN CHARACTER - COMPLETE DESIGN SYSTEM
   ========================================== */

:root {
    --ivory: #FFFAF7;
    --white: #FFFFFF;
    --blush: #F2DFE2;
    --rose: #BD7885;
    --rose-dark: #9F5F6D;
    --plum: #49383F;
    --muted: #725B63;
    --border: #E8D6D8;
    --sage-bg: #EDF4EE;
    --sage-text: #355D49;
    --warning-bg: #FFF3DF;
    --warning-text: #76552A;
    --error-bg: #FCEBEC;
    --error-text: #923E4B;
}

/* ===== MAIN APP BACKGROUND ===== */

.stApp {
    background: linear-gradient(135deg, #FFFAF7 0%, #F8EEEE 100%) !important;
    color: var(--plum) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.block-container {
    max-width: 1180px !important;
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
}

/* ===== HEADINGS ===== */

h1, h2, h3, h4 {
    font-family: 'Playfair Display', serif !important;
    color: var(--plum) !important;
}

h1 {
    font-size: 2.5rem !important;
}

h2 {
    font-size: 1.9rem !important;
}

h3 {
    font-size: 1.35rem !important;
}

/* ===== GENERAL TEXT ===== */

.stApp p,
.stApp li,
.stApp span,
.stApp label {
    color: var(--plum);
}

.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p {
    color: var(--muted) !important;
}

.mc-kicker {
    color: var(--rose-dark) !important;
    text-transform: uppercase;
    letter-spacing: .15em;
    font-size: .72rem;
    font-weight: 700;
}

.mc-muted {
    color: var(--muted) !important;
    font-size: .9rem;
}

/* ===== SIDEBAR ===== */

[data-testid="stSidebar"] {
    background: #F2DFE2 !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: var(--plum) !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: var(--plum) !important;
}

/* ===== CARDS AND FORMS ===== */

.mc-card {
    background: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 20px !important;
    padding: 22px !important;
    margin: 12px 0 18px !important;
}

[data-testid="stForm"] {
    background: #FFFAF7 !important;
    border: 1px solid var(--border) !important;
    border-radius: 20px !important;
    padding: 20px !important;
}

/* ===== INPUT FIELDS ===== */

.stApp input,
.stApp textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    background-color: #FFFAF7 !important;
    color: #49383F !important;
    -webkit-text-fill-color: #49383F !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 12px !important;
    caret-color: #BD7885 !important;
}

/* Placeholder text */
.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #927A81 !important;
    -webkit-text-fill-color: #927A81 !important;
    opacity: 1 !important;
}

/* Input labels */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #49383F !important;
    font-weight: 600 !important;
}

/* Focus effect */
.stApp input:focus,
.stApp textarea:focus {
    border: 1px solid #BD7885 !important;
    box-shadow: 0 0 0 2px #F2DFE2 !important;
}

/* ===== DROPDOWNS ===== */

[data-baseweb="select"] > div {
    background: #FFFAF7 !important;
    color: #49383F !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 12px !important;
}

[data-baseweb="select"] input {
    color: #49383F !important;
    -webkit-text-fill-color: #49383F !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #FFFAF7 !important;
    color: #49383F !important;
}

[data-baseweb="menu"] li {
    color: #49383F !important;
}

[data-baseweb="menu"] li:hover {
    background: #F2DFE2 !important;
}

/* ===== DATE PICKERS ===== */

[data-testid="stDateInput"] input {
    background: #FFFAF7 !important;
    color: #49383F !important;
    -webkit-text-fill-color: #49383F !important;
}

[data-testid="stDateInput"] button {
    color: #BD7885 !important;
}

/* ===== PHOTO UPLOADER ===== */

[data-testid="stFileUploader"] {
    background: #FFFAF7 !important;
    border-radius: 16px !important;
}

[data-testid="stFileUploader"] section {
    background: #FFF5F3 !important;
    border: 1px dashed #BD7885 !important;
    border-radius: 16px !important;
}

[data-testid="stFileUploader"] p,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] small {
    color: #725B63 !important;
}

[data-testid="stFileUploader"] button {
    background: #F2DFE2 !important;
    color: #49383F !important;
    border: 1px solid #BD7885 !important;
    border-radius: 10px !important;
}

/* ===== BUTTONS ===== */

.stApp div.stButton > button,
.stApp div.stFormSubmitButton > button {
    background: #BD7885 !important;
    color: #FFFFFF !important;
    border: 1px solid #BD7885 !important;
    border-radius: 13px !important;
    font-weight: 600 !important;
    transition: all .2s ease;
}

.stApp div.stButton > button:hover,
.stApp div.stFormSubmitButton > button:hover {
    background: #9F5F6D !important;
    color: #FFFFFF !important;
    border-color: #9F5F6D !important;
    transform: translateY(-1px);
}

/* ===== NOTIFICATION BOXES - IMPORTANT FIX ===== */

/* Information messages - replaces dark blue boxes */
[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]),
[data-testid="stAlert"][kind="info"] {
    background: #F2DFE2 !important;
    border: 1px solid #E8C8CE !important;
    border-radius: 15px !important;
    color: #49383F !important;
}

/* Success messages - replaces dark green boxes */
[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]),
[data-testid="stAlert"][kind="success"] {
    background: #EDF4EE !important;
    border: 1px solid #C9DDCE !important;
    border-radius: 15px !important;
    color: #355D49 !important;
}

/* Warning messages */
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]),
[data-testid="stAlert"][kind="warning"] {
    background: #FFF3DF !important;
    border: 1px solid #EBD9B9 !important;
    border-radius: 15px !important;
    color: #76552A !important;
}

/* Error messages */
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]),
[data-testid="stAlert"][kind="error"] {
    background: #FCEBEC !important;
    border: 1px solid #EBC9CE !important;
    border-radius: 15px !important;
    color: #923E4B !important;
}

/* Text inside all notification boxes */
[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: inherit !important;
}

/* ===== METRIC CARDS ===== */

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 18px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"] {
    color: #725B63 !important;
}

[data-testid="stMetricValue"] {
    color: #49383F !important;
}

/* ===== CHECKBOXES ===== */

[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] p {
    color: #49383F !important;
}

/* ===== PROGRESS BARS ===== */

[data-testid="stProgressBar"] {
    background: #F2DFE2 !important;
    border-radius: 20px !important;
}

[data-testid="stProgressBar"] > div > div {
    background: #BD7885 !important;
    border-radius: 20px !important;
}

/* ===== EXPANDERS ===== */

[data-testid="stExpander"] {
    background: #FFFAF7 !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 15px !important;
}

[data-testid="stExpander"] summary {
    color: #49383F !important;
}

/* ===== DIVIDERS ===== */

hr {
    border-color: #E8D6D8 !important;
}

/* ===== RESPONSIVE DESIGN ===== */

@media (max-width: 768px) {
    .block-container {
        padding: 1rem !important;
    }

    h1 {
        font-size: 2rem !important;
    }

    h2 {
        font-size: 1.6rem !important;
    }

    .mc-card {
        padding: 16px !important;
    }

    [data-testid="stForm"] {
        padding: 14px !important;
    }
}

/* =====================================
   FINAL OVERRIDES - OUTFITS, PHOTOS,
   ALERTS AND DATE PICKERS
   ===================================== */

/* ALL INFO, SUCCESS, WARNING AND ERROR BOXES */
.stApp [data-testid="stAlert"],
.stApp [data-testid="stAlert"] > div,
.stApp [role="alert"] {
    background: #FFF0F1 !important;
    background-color: #FFF0F1 !important;
    color: #49383F !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 15px !important;
    box-shadow: none !important;
}

.stApp [data-testid="stAlert"] *,
.stApp [role="alert"] * {
    color: #49383F !important;
    -webkit-text-fill-color: #49383F !important;
}

/* SUCCESS MESSAGES */
.stApp [data-testid="stAlert"][kind="success"] {
    background: #EDF4EE !important;
    border-color: #C9DDCE !important;
}

/* WARNING MESSAGES */
.stApp [data-testid="stAlert"][kind="warning"] {
    background: #FFF3DF !important;
}

/* ERROR MESSAGES */
.stApp [data-testid="stAlert"][kind="error"] {
    background: #FCEBEC !important;
}

/* EMPTY STATE AND MESSAGE CONTAINERS */
.stApp [data-testid="stEmptyState"],
.stApp [data-testid="stNotificationContent"],
.stApp [data-testid="stAlertContentInfo"],
.stApp [data-testid="stAlertContentSuccess"] {
    background: #FFF0F1 !important;
    color: #49383F !important;
    border-radius: 15px !important;
}

.stApp [data-testid="stEmptyState"] *,
.stApp [data-testid="stNotificationContent"] * {
    color: #49383F !important;
}

/* DATE INPUT FIELD */
.stApp [data-testid="stDateInput"] input {
    background: #FFFAF7 !important;
    background-color: #FFFAF7 !important;
    color: #49383F !important;
    -webkit-text-fill-color: #49383F !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 12px !important;
    color-scheme: light !important;
}

/* DATE PICKER CALENDAR POPUP */
[data-baseweb="calendar"],
[data-baseweb="datepicker"],
[data-baseweb="popover"] [data-baseweb="calendar"] {
    background: #FFFAF7 !important;
    color: #49383F !important;
}

/* CALENDAR MONTH AND YEAR */
[data-baseweb="calendar"] *,
[data-baseweb="datepicker"] * {
    color: #49383F !important;
}

/* CALENDAR DAY BUTTONS */
[data-baseweb="calendar"] button {
    background: #FFFAF7 !important;
    color: #49383F !important;
    border-radius: 8px !important;
}

/* SELECTED DATE */
[data-baseweb="calendar"] button[aria-selected="true"] {
    background: #BD7885 !important;
    color: #FFFFFF !important;
}

/* HOVER DATE */
[data-baseweb="calendar"] button:hover {
    background: #F2DFE2 !important;
    color: #49383F !important;
}

/* CALENDAR POPOVER */
[data-baseweb="popover"] > div {
    background: #FFFAF7 !important;
    border: 1px solid #E8D6D8 !important;
    border-radius: 14px !important;
}

/* PHOTO UPLOADER */
.stApp [data-testid="stFileUploader"],
.stApp [data-testid="stFileUploader"] section,
.stApp [data-testid="stFileUploader"] section > div {
    background: #FFFAF7 !important;
    color: #49383F !important;
}

.stApp [data-testid="stFileUploader"] section {
    border: 1px dashed #BD7885 !important;
    border-radius: 15px !important;
}

.stApp [data-testid="stFileUploader"] p,
.stApp [data-testid="stFileUploader"] span,
.stApp [data-testid="stFileUploader"] small {
    color: #725B63 !important;
    -webkit-text-fill-color: #725B63 !important;
}

/* OUTFIT PLANNER AND PHOTO PAGE EXPANDERS */
.stApp [data-testid="stExpander"],
.stApp [data-testid="stExpander"] details,
.stApp [data-testid="stExpander"] summary {
    background: #FFFAF7 !important;
    color: #49383F !important;
    border-color: #E8D6D8 !important;
}

/* GENERAL TEXT READABILITY */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] span {
    color: #49383F;
}

/* REMOVE UNWANTED DARK SHADOWS */
.stApp [data-testid="stAlert"],
.stApp [data-testid="stFileUploader"],
.stApp [data-testid="stExpander"] {
    box-shadow: none !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------- DATABASE HELPERS --------------------

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS moods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_date TEXT NOT NULL,
            mood TEXT NOT NULL,
            note TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS diary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_date TEXT NOT NULL,
            title TEXT NOT NULL,
            body TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT DEFAULT 'Personal',
            due_date TEXT DEFAULT '',
            done INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS outfits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_date TEXT NOT NULL,
            outfit_name TEXT NOT NULL,
            details TEXT DEFAULT '',
            occasion TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            entry_date TEXT NOT NULL,
            caption TEXT DEFAULT '',
            image_path TEXT NOT NULL
        );
        """)


def read_rows(sql, params=()):
    with get_conn() as conn:
        return conn.execute(sql, params).fetchall()


def run_sql(sql, params=()):
    with get_conn() as conn:
        conn.execute(sql, params)
        conn.commit()


init_db()


# -------------------- AFFIRMATIONS --------------------

affirmations = [
    "I am becoming the woman I've always dreamed of being.",
    "I do not have to rush what is meant for me.",
    "Small steps still move me forward.",
    "I deserve a life that feels as good as it looks.",
    "I can begin again, as many times as I need.",
    "I am allowed to take up space and be proud of myself.",
    "My pace is valid. My progress is real.",
    "I choose consistency over perfection.",
]


# -------------------- SIDEBAR --------------------

st.sidebar.markdown(
    "<div class='mc-kicker'>your personal space</div>",
    unsafe_allow_html=True
)

st.sidebar.title("MAIN CHARACTER ✨")
st.sidebar.caption("Your life. Your era.")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Mood tracker",
        "My diary",
        "Goals",
        "Outfit planner",
        "Photo memories",
        "Affirmations"
    ],
    label_visibility="collapsed",
)

st.sidebar.divider()
st.sidebar.caption("A little space to romanticise your everyday life.")


# -------------------- HOME --------------------

if page == "Home":

    today = date.today().isoformat()

    today_mood = read_rows(
        "SELECT * FROM moods WHERE entry_date=? ORDER BY id DESC LIMIT 1",
        (today,),
    )

    all_goals = read_rows("SELECT * FROM goals")

    completed_goals = sum(
        1 for goal in all_goals if goal["done"]
    )

    diary_count = read_rows(
        "SELECT COUNT(*) AS total FROM diary"
    )[0]["total"]

    memory_count = read_rows(
        "SELECT COUNT(*) AS total FROM memories"
    )[0]["total"]

    st.markdown(
        "<div class='mc-kicker'>a fresh page, a fresh beginning</div>",
        unsafe_allow_html=True
    )

    st.title("Your life. Your era. ✨")

    st.write(date.today().strftime("%A, %d %B %Y"))

    st.markdown("""
    <div class="mc-card">
      <h3 style="margin-top:0">Welcome back, main character.</h3>
      <p style="margin-bottom:0;color:#88777d">
        Make today a day worth remembering — one little moment at a time.
      </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Goals completed",
        f"{completed_goals}/{len(all_goals)}"
    )

    c2.metric("Diary entries", diary_count)
    c3.metric("Saved memories", memory_count)

    st.subheader("Today's check-in")

    if today_mood:
        st.success(
            f"Your latest mood today: {today_mood[0]['mood']}"
        )

        if today_mood[0]["note"]:
            st.caption(today_mood[0]["note"])
    else:
        st.info(
            "You haven't checked in today. "
            "Visit Mood tracker to record how you're feeling."
        )

    st.subheader("A note to yourself 💌")

    st.markdown(
        f"<div class='mc-card'>"
        f"<div class='mc-kicker'>today's affirmation</div>"
        f"<h3>{random.choice(affirmations)}</h3>"
        f"</div>",
        unsafe_allow_html=True,
    )


# -------------------- MOOD TRACKER --------------------

elif page == "Mood tracker":

    st.title("Mood tracker 🌷")
    st.write("Check in with yourself. No feeling is too small to name.")

    with st.form("mood_form", clear_on_submit=True):

        mood_date = st.date_input(
            "Date",
            value=date.today()
        )

        mood = st.selectbox(
            "How are you feeling?",
            [
                "😊 Happy",
                "🥰 Loved",
                "😌 Calm",
                "✨ Excited",
                "😐 Okay",
                "🥺 Anxious",
                "😔 Sad",
                "😤 Frustrated",
                "😴 Tired"
            ],
        )

        note = st.text_area(
            "Anything you'd like to note? (optional)"
        )

        submitted = st.form_submit_button("Save mood")

    if submitted:

        run_sql(
            "INSERT INTO moods(entry_date,mood,note) VALUES(?,?,?)",
            (mood_date.isoformat(), mood, note.strip()),
        )

        st.success(
            "Mood saved. Thank you for checking in with yourself."
        )

    st.subheader("Your recent check-ins")

    rows = read_rows(
        "SELECT * FROM moods ORDER BY entry_date DESC, id DESC LIMIT 30"
    )

    if rows:

        for row in rows:

            st.markdown(
                f"<div class='mc-card'>"
                f"<b>{row['entry_date']}</b> &nbsp; {row['mood']}<br>"
                f"<span class='mc-muted'>"
                f"{row['note'] or 'No note added.'}"
                f"</span></div>",
                unsafe_allow_html=True,
            )

    else:
        st.info("Your mood history will appear here.")


# -------------------- PERSONAL DIARY --------------------

elif page == "My diary":

    st.title("Dear me... 📖")

    st.write(
        "A private corner for your thoughts, little wins and everything in between."
    )

    with st.form("diary_form", clear_on_submit=True):

        entry_date = st.date_input(
            "Entry date",
            value=date.today()
        )

        title = st.text_input(
            "Give this entry a title",
            placeholder="A day I want to remember"
        )

        body = st.text_area(
            "Write whatever is on your mind",
            height=180,
            placeholder="Dear me..."
        )

        submitted = st.form_submit_button("Save diary entry")

    if submitted:

        if title.strip() and body.strip():

            run_sql(
                "INSERT INTO diary(entry_date,title,body) VALUES(?,?,?)",
                (entry_date.isoformat(), title.strip(), body.strip()),
            )

            st.success("Your entry has been saved.")

        else:
            st.error("Please add both a title and your entry.")

    st.subheader("Past entries")

    rows = read_rows(
        "SELECT * FROM diary ORDER BY entry_date DESC, id DESC"
    )

    if rows:

        for row in rows:

            with st.expander(
                f"{row['entry_date']} · {row['title']}"
            ):

                st.write(row["body"])

                if st.button(
                    "Delete this entry",
                    key=f"del_diary_{row['id']}"
                ):

                    run_sql(
                        "DELETE FROM diary WHERE id=?",
                        (row["id"],)
                    )

                    st.rerun()

    else:
        st.info("Your first diary entry is waiting to be written.")


# -------------------- GOALS --------------------

elif page == "Goals":

    st.title("Little by little, I level up. 🎯")
    st.write("Make room for the things you're becoming.")

    with st.form("goal_form", clear_on_submit=True):

        goal_title = st.text_input(
            "What's the goal?",
            placeholder="Read 10 pages every day"
        )

        category = st.selectbox(
            "Area of life",
            [
                "Personal",
                "Career",
                "Health & wellness",
                "Learning",
                "Money",
                "Fun"
            ],
        )

        due = st.date_input(
            "Target date",
            value=date.today()
        )

        submitted = st.form_submit_button("Add goal")

    if submitted:

        if goal_title.strip():

            run_sql(
                "INSERT INTO goals(title,category,due_date,created_at) VALUES(?,?,?,?)",
                (
                    goal_title.strip(),
                    category,
                    due.isoformat(),
                    datetime.now().isoformat()
                ),
            )

            st.success("Goal added. You've got this.")

        else:
            st.error("Give your goal a name first.")

    goals = read_rows(
        "SELECT * FROM goals ORDER BY done ASC, due_date ASC, id DESC"
    )

    if goals:

        done_count = sum(
            1 for goal in goals if goal["done"]
        )

        st.progress(
            done_count / len(goals),
            text=f"{done_count} of {len(goals)} goals completed"
        )

        for goal in goals:

            left, right = st.columns([5, 1])

            left.markdown(
                f"**{goal['title']}**  \n"
                f"<span class='mc-muted'>"
                f"{goal['category']} · Target: "
                f"{goal['due_date'] or 'Not set'}"
                f"</span>",
                unsafe_allow_html=True,
            )

            checked = right.checkbox(
                "Done",
                value=bool(goal["done"]),
                key=f"goal_{goal['id']}"
            )

            if checked != bool(goal["done"]):

                run_sql(
                    "UPDATE goals SET done=? WHERE id=?",
                    (int(checked), goal["id"])
                )

                st.rerun()

            if st.button(
                "Delete goal",
                key=f"del_goal_{goal['id']}"
            ):

                run_sql(
                    "DELETE FROM goals WHERE id=?",
                    (goal["id"],)
                )

                st.rerun()

    else:
        st.info("Add your first goal above.")


# -------------------- OUTFIT PLANNER --------------------

elif page == "Outfit planner":

    st.title("Today's fit 👗")

    st.write(
        "Plan your looks and keep outfit ideas in one place."
    )

    with st.form("outfit_form", clear_on_submit=True):

        outfit_date = st.date_input(
            "Date",
            value=date.today()
        )

        outfit_name = st.text_input(
            "Outfit name",
            placeholder="Coffee date look"
        )

        occasion = st.selectbox(
            "Occasion",
            [
                "Everyday",
                "Work / school",
                "Date night",
                "Brunch",
                "Event",
                "Travel",
                "Other"
            ],
        )

        details = st.text_area(
            "Outfit details",
            placeholder="Cream trousers, white top, gold hoops, brown sandals...",
        )

        submitted = st.form_submit_button("Save outfit idea")

    if submitted:

        if outfit_name.strip():

            run_sql(
                "INSERT INTO outfits(entry_date,outfit_name,details,occasion) VALUES(?,?,?,?)",
                (
                    outfit_date.isoformat(),
                    outfit_name.strip(),
                    details.strip(),
                    occasion
                ),
            )

            st.success("Outfit idea saved.")

        else:
            st.error("Add an outfit name first.")

    st.subheader("Your outfit ideas")

    outfits = read_rows(
        "SELECT * FROM outfits ORDER BY entry_date DESC, id DESC"
    )

    if outfits:

        for outfit in outfits:

            with st.expander(
                f"{outfit['entry_date']} · {outfit['outfit_name']}"
            ):

                st.caption(outfit["occasion"])
                st.write(outfit["details"] or "No details added.")

                if st.button(
                    "Delete outfit",
                    key=f"del_outfit_{outfit['id']}"
                ):

                    run_sql(
                        "DELETE FROM outfits WHERE id=?",
                        (outfit["id"],)
                    )

                    st.rerun()

    else:
        st.info(
            "Your outfit inspiration board is ready for its first idea."
        )


# -------------------- PHOTO MEMORIES --------------------

elif page == "Photo memories":

    st.title("Little moments, big memories 📸")

    st.write("Save the moments you want to look back on.")

    with st.form("memory_form", clear_on_submit=True):

        memory_date = st.date_input(
            "Memory date",
            value=date.today()
        )

        caption = st.text_input(
            "Caption",
            placeholder="A day that felt like sunshine"
        )

        photo = st.file_uploader(
            "Choose a photo",
            type=["png", "jpg", "jpeg", "webp"]
        )

        submitted = st.form_submit_button("Save memory")

    if submitted:

        if photo is not None:

            safe_name = (
                f"{datetime.now().strftime('%Y%m%d%H%M%S%f')}_"
                f"{Path(photo.name).name}"
            )

            destination = UPLOAD_DIR / safe_name
            destination.write_bytes(photo.getbuffer())

            run_sql(
                "INSERT INTO memories(entry_date,caption,image_path) VALUES(?,?,?)",
                (
                    memory_date.isoformat(),
                    caption.strip(),
                    str(destination)
                ),
            )

            st.success("Memory saved.")

        else:
            st.error("Please choose a photo.")

    memories = read_rows(
        "SELECT * FROM memories ORDER BY entry_date DESC, id DESC"
    )

    if memories:

        columns = st.columns(3)

        for index, memory in enumerate(memories):

            with columns[index % 3]:

                image_path = Path(memory["image_path"])

                if image_path.exists():

                    st.image(
                        str(image_path),
                        use_container_width=True
                    )

                    st.caption(
                        f"{memory['entry_date']} · {memory['caption']}"
                    )

                    if st.button(
                        "Delete memory",
                        key=f"del_memory_{memory['id']}"
                    ):

                        image_path.unlink(missing_ok=True)

                        run_sql(
                            "DELETE FROM memories WHERE id=?",
                            (memory["id"],)
                        )

                        st.rerun()

                else:
                    st.caption(
                        f"Image unavailable: {memory['caption']}"
                    )

    else:
        st.info(
            "Your saved photos will appear here like a little digital scrapbook."
        )


# -------------------- AFFIRMATIONS --------------------

elif page == "Affirmations":

    st.title("A little reminder, just for you 💌")

    st.write("Take what you need today.")

    if "affirmation" not in st.session_state:

        st.session_state.affirmation = random.choice(affirmations)

    st.markdown(
        f"<div class='mc-card' style='padding:36px;text-align:center'>"
        f"<div class='mc-kicker'>a note to self</div>"
        f"<h2>{st.session_state.affirmation}</h2>"
        f"</div>",
        unsafe_allow_html=True,
    )

    if st.button("Give me another one ✨"):

        st.session_state.affirmation = random.choice(affirmations)

        st.rerun()


# -------------------- FOOTER --------------------

st.sidebar.divider()
st.sidebar.caption("Made with ♡ for your main-character era.")

import sqlite3
import random
from datetime import date, datetime
from pathlib import Path

import streamlit as st

# -------------------- APP SETUP --------------------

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

# -------------------- DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --ink: #40372f;
    --muted: #887d72;
    --cream: #f7f3ed;
    --rose: #c58f83;
}

.stApp {
    background: linear-gradient(135deg, #fbf8f3 0%, #f3eee6 100%);
    color: var(--ink);
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--ink);
}

p, div, label, span {
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #eee7dc;
}

div[data-testid="stMetric"] {
    background: #fffdfa;
    border: 1px solid #e8ded1;
    padding: 16px;
    border-radius: 16px;
}

div.stButton > button {
    border-radius: 12px;
    border: 1px solid #d9c7b9;
    background: #8b6d5c;
    color: white;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #725746;
    color: white;
    border-color: #725746;
}

div[data-testid="stForm"] {
    background: #fffdfa;
    border: 1px solid #e8ded1;
    padding: 18px;
    border-radius: 16px;
}

.mc-card {
    background: #fffdfa;
    border: 1px solid #e8ded1;
    border-radius: 18px;
    padding: 18px 20px;
    margin: 8px 0 14px 0;
}

.mc-muted {
    color: #887d72;
    font-size: .9rem;
}

.mc-kicker {
    color: #a27d6c;
    text-transform: uppercase;
    letter-spacing: .16em;
    font-size: .72rem;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# -------------------- DATABASE --------------------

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


init_db()


def query(sql, params=()):
    with get_conn() as conn:
        return conn.execute(sql, params).fetchall()


def execute(sql, params=()):
    with get_conn() as conn:
        conn.execute(sql, params)
        conn.commit()


# -------------------- NAVIGATION --------------------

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

# -------------------- HOME PAGE --------------------

if page == "Home":

    today = date.today().isoformat()

    moods = query(
        "SELECT * FROM moods WHERE entry_date=? ORDER BY id DESC LIMIT 1",
        (today,)
    )

    goals = query("SELECT * FROM goals")

    completed = sum(1 for g in goals if g["done"])

    diary_count = query(
        "SELECT COUNT(*) AS n FROM diary"
    )[0]["n"]

    memory_count = query(
        "SELECT COUNT(*) AS n FROM memories"
    )[0]["n"]

    st.markdown(
        "<div class='mc-kicker'>A fresh page, a fresh beginning</div>",
        unsafe_allow_html=True
    )

    st.title("Your life. Your era. ✨")

    st.write(f"**{date.today().strftime('%A, %d %B %Y')}**")

    st.markdown("""
    <div class='mc-card'>
        <h3 style='margin:0'>Welcome back, main character.</h3>
        <p style='margin-bottom:0;color:#887d72'>
            Make today a day worth remembering — one little moment at a time.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    c1.metric("Goals completed", f"{completed}/{len(goals)}")
    c2.metric("Diary entries", diary_count)
    c3.metric("Saved memories", memory_count)

    st.subheader("Today's check-in")

    if moods:
        st.success(f"Your latest mood today: {moods[0]['mood']}")

        if moods[0]["note"]:
            st.caption(moods[0]["note"])
    else:
        st.info(
            "You haven't checked in today. "
            "Visit Mood tracker to record how you're feeling."
        )

    st.subheader("A note to yourself 💌")

    st.markdown(
        f"""
        <div class='mc-card'>
            <div class='mc-kicker'>Today's affirmation</div>
            <h3>{random.choice(affirmations)}</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption(
        "Use the menu on the left to add a mood check-in, "
        "write in your diary, plan outfits and save memories."
    )


# -------------------- MOOD TRACKER --------------------

elif page == "Mood tracker":

    st.title("Mood tracker 🌷")
    st.write("Check in with yourself. No feeling is too small to name.")

    with st.form("mood_form", clear_on_submit=True):

        mood_date = st.date_input("Date", value=date.today())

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
            ]
        )

        note = st.text_area(
            "Anything you'd like to note? (optional)",
            placeholder="What has been on your mind?"
        )

        submitted = st.form_submit_button("Save mood")

    if submitted:

        execute(
            "INSERT INTO moods(entry_date,mood,note) VALUES(?,?,?)",
            (mood_date.isoformat(), mood, note.strip())
        )

        st.success("Mood saved. Thank you for checking in with yourself.")

    st.subheader("Your recent check-ins")

    rows = query(
        "SELECT * FROM moods ORDER BY entry_date DESC, id DESC LIMIT 30"
    )

    if rows:

        for row in rows:

            st.markdown(
                f"""
                <div class='mc-card'>
                    <b>{row['entry_date']}</b>
                    &nbsp; {row['mood']}<br>
                    <span class='mc-muted'>
                        {row['note'] or 'No note added.'}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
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

        entry_date = st.date_input("Entry date", value=date.today())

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

            execute(
                "INSERT INTO diary(entry_date,title,body) VALUES(?,?,?)",
                (entry_date.isoformat(), title.strip(), body.strip())
            )

            st.success("Your entry has been saved.")

        else:
            st.error("Please add both a title and your entry.")

    st.subheader("Past entries")

    rows = query(
        "SELECT * FROM diary ORDER BY entry_date DESC, id DESC"
    )

    if rows:

        for row in rows:

            with st.expander(f"{row['entry_date']} · {row['title']}"):

                st.write(row["body"])

                if st.button(
                    "Delete this entry",
                    key=f"del_diary_{row['id']}"
                ):

                    execute(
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
            ]
        )

        due = st.date_input("Target date", value=date.today())

        submitted = st.form_submit_button("Add goal")

    if submitted:

        if goal_title.strip():

            execute(
                """
                INSERT INTO goals(title,category,due_date,created_at)
                VALUES(?,?,?,?)
                """,
                (
                    goal_title.strip(),
                    category,
                    due.isoformat(),
                    datetime.now().isoformat()
                )
            )

            st.success("Goal added. You've got this.")

        else:
            st.error("Give your goal a name first.")

    rows = query(
        "SELECT * FROM goals ORDER BY done ASC, due_date ASC, id DESC"
    )

    if rows:

        done_count = sum(1 for r in rows if r["done"])

        st.progress(
            done_count / len(rows),
            text=f"{done_count} of {len(rows)} goals completed"
        )

        for row in rows:

            c1, c2 = st.columns([5, 1])

            c1.markdown(
                f"""
                **{'~~' + row['title'] + '~~' if row['done'] else row['title']}**

                <span class='mc-muted'>
                    {row['category']} · Target: {row['due_date'] or 'Not set'}
                </span>
                """,
                unsafe_allow_html=True
            )

            checked = c2.checkbox(
                "Done",
                value=bool(row["done"]),
                key=f"goal_{row['id']}"
            )

            if checked != bool(row["done"]):

                execute(
                    "UPDATE goals SET done=? WHERE id=?",
                    (int(checked), row["id"])
                )

                st.rerun()

            if st.button(
                "Delete goal",
                key=f"del_goal_{row['id']}"
            ):

                execute(
                    "DELETE FROM goals WHERE id=?",
                    (row["id"],)
                )

                st.rerun()

    else:
        st.info("Add your first goal above.")


# -------------------- OUTFIT PLANNER --------------------

elif page == "Outfit planner":

    st.title("Today's fit 👗")

    st.write("Plan your looks and keep outfit ideas in one place.")

    with st.form("outfit_form", clear_on_submit=True):

        outfit_date = st.date_input("Date", value=date.today())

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
            ]
        )

        details = st.text_area(
            "Outfit details",
            placeholder="Cream trousers, white top, gold hoops, brown sandals..."
        )

        submitted = st.form_submit_button("Save outfit idea")

    if submitted:

        if outfit_name.strip():

            execute(
                """
                INSERT INTO outfits(entry_date,outfit_name,details,occasion)
                VALUES(?,?,?,?)
                """,
                (
                    outfit_date.isoformat(),
                    outfit_name.strip(),
                    details.strip(),
                    occasion
                )
            )

            st.success("Outfit idea saved.")

        else:
            st.error("Add an outfit name first.")

    st.subheader("Your outfit ideas")

    rows = query(
        "SELECT * FROM outfits ORDER BY entry_date DESC, id DESC"
    )

    if rows:

        for row in rows:

            with st.expander(
                f"{row['entry_date']} · {row['outfit_name']}"
            ):

                st.caption(row["occasion"])

                st.write(row["details"] or "No details added.")

                if st.button(
                    "Delete outfit",
                    key=f"del_outfit_{row['id']}"
                ):

                    execute(
                        "DELETE FROM outfits WHERE id=?",
                        (row["id"],)
                    )

                    st.rerun()

    else:
        st.info("Your outfit inspiration board is ready for its first idea.")


# -------------------- PHOTO MEMORIES --------------------

elif page == "Photo memories":

    st.title("Little moments, big memories 📸")

    st.write("Save the moments you want to look back on.")

    with st.form("memory_form", clear_on_submit=True):

        memory_date = st.date_input("Memory date", value=date.today())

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

            execute(
                """
                INSERT INTO memories(entry_date,caption,image_path)
                VALUES(?,?,?)
                """,
                (
                    memory_date.isoformat(),
                    caption.strip(),
                    str(destination)
                )
            )

            st.success("Memory saved.")

        else:
            st.error("Please choose a photo.")

    rows = query(
        "SELECT * FROM memories ORDER BY entry_date DESC, id DESC"
    )

    if rows:

        cols = st.columns(3)

        for index, row in enumerate(rows):

            with cols[index % 3]:

                image_path = Path(row["image_path"])

                if image_path.exists():

                    st.image(
                        str(image_path),
                        use_container_width=True
                    )

                    st.caption(
                        f"{row['entry_date']} · {row['caption']}"
                    )

                    if st.button(
                        "Delete memory",
                        key=f"del_memory_{row['id']}"
                    ):

                        image_path.unlink(missing_ok=True)

                        execute(
                            "DELETE FROM memories WHERE id=?",
                            (row["id"],)
                        )

                        st.rerun()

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
        f"""
        <div class='mc-card' style='padding:36px;text-align:center'>
            <div class='mc-kicker'>A note to self</div>
            <h2 style='font-size:2rem'>
                {st.session_state.affirmation}
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Give me another one ✨"):

        st.session_state.affirmation = random.choice(affirmations)

        st.rerun()


# -------------------- FOOTER --------------------

st.sidebar.divider()
st.sidebar.caption("Made with ♡ for your main-character era.")

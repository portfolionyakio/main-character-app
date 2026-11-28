# ---------- Goals ----------
elif page == "Goals":
    st.title("Little by little, I level up. 🎯")
    st.write("Make room for the things you're becoming.")
    with st.form("goal_form", clear_on_submit=True):
        goal_title = st.text_input("What's the goal?", placeholder="Read 10 pages every day")
        category = st.selectbox("Area of life", ["Personal", "Career", "Health & wellness", "Learning", "Money", "Fun"])
        due = st.date_input("Target date", value=date.today())
        submitted = st.form_submit_button("Add goal")
    if submitted:
        if goal_title.strip():
            execute("INSERT INTO goals(title,category,due_date,created_at) VALUES(?,?,?,?)",
                    (goal_title.strip(), category, due.isoformat(), datetime.now().isoformat()))
            st.success("Goal added. You've got this.")
        else:
            st.error("Give your goal a name first.")
    rows = query("SELECT * FROM goals ORDER BY done ASC, due_date ASC, id DESC")
    if rows:
        done_count = sum(1 for r in rows if r["done"])
        st.progress(done_count / len(rows), text=f"{done_count} of {len(rows)} goals completed")
        for row in rows:
            c1, c2 = st.columns([5, 1])
            c1.markdown(f"**{'~~' + row['title'] + '~~' if row['done'] else row['title']}**  \n<span class='mc-muted'>{row['category']} · Target: {row['due_date'] or 'Not set'}</span>", unsafe_allow_html=True)
            if c2.checkbox("Done", value=bool(row["done"]), key=f"goal_{row['id']}"):
                if not row["done"]:
                    execute("UPDATE goals SET done=1 WHERE id=?", (row["id"],))
                    st.rerun()
            elif row["done"]:
                execute("UPDATE goals SET done=0 WHERE id=?", (row["id"],))
                st.rerun()
            if st.button("Delete goal", key=f"del_goal_{row['id']}"):
                execute("DELETE FROM goals WHERE id=?", (row["id"],))
                st.rerun()
    else:
        st.info("Add your first goal above.")

# ---------- Outfit planner ----------
elif page == "Outfit planner":
    st.title("Today's fit 👗")
    st.write("Plan your looks and keep outfit ideas in one place.")
    with st.form("outfit_form", clear_on_submit=True):
        outfit_date = st.date_input("Date", value=date.today())
        outfit_name = st.text_input("Outfit name", placeholder="Coffee date look")
        occasion = st.selectbox("Occasion", ["Everyday", "Work / school", "Date night", "Brunch", "Event", "Travel", "Other"])
        details = st.text_area("Outfit details", placeholder="Cream trousers, white top, gold hoops, brown sandals...")
        submitted = st.form_submit_button("Save outfit idea")
    if submitted:
        if outfit_name.strip():
            execute("INSERT INTO outfits(entry_date,outfit_name,details,occasion) VALUES(?,?,?,?)",
                    (outfit_date.isoformat(), outfit_name.strip(), details.strip(), occasion))
            st.success("Outfit idea saved.")
        else:
            st.error("Add an outfit name first.")
    st.subheader("Your outfit ideas")
    rows = query("SELECT * FROM outfits ORDER BY entry_date DESC, id DESC")
    if rows:
        for row in rows:
            with st.expander(f"{row['entry_date']} · {row['outfit_name']}"):
                st.caption(row["occasion"])
                st.write(row["details"] or "No details added.")
                if st.button("Delete outfit", key=f"del_outfit_{row['id']}"):
                    execute("DELETE FROM outfits WHERE id=?", (row["id"],))
                    st.rerun()
    else:
        st.info("Your outfit inspiration board is ready for its first idea.")

# ---------- Photo memories ----------
elif page == "Photo memories":
    st.title("Little moments, big memories 📸")
    st.write("Save the moments you want to look back on.")
    with st.form("memory_form", clear_on_submit=True):
        memory_date = st.date_input("Memory date", value=date.today())
        caption = st.text_input("Caption", placeholder="A day that felt like sunshine")
        photo = st.file_uploader("Choose a photo", type=["png", "jpg", "jpeg", "webp"])
        submitted = st.form_submit_button("Save memory")
    if submitted:
        if photo is not None:
            safe_name = f"{datetime.now().strftime('%Y%m%d%H%M%S%f')}_{Path(photo.name).name}"
            destination = UPLOAD_DIR / safe_name
            destination.write_bytes(photo.getbuffer())
            execute("INSERT INTO memories(entry_date,caption,image_path) VALUES(?,?,?)",
                    (memory_date.isoformat(), caption.strip(), str(destination)))
            st.success("Memory saved.")
        else:
            st.error("Please choose a photo.")
    rows = query("SELECT * FROM memories ORDER BY entry_date DESC, id DESC")
    if rows:
        cols = st.columns(3)
        for index, row in enumerate(rows):
            with cols[index % 3]:
                image_path = Path(row["image_path"])
                if image_path.exists():
                    st.image(str(image_path), use_container_width=True)
                    st.caption(f"{row['entry_date']} · {row['caption']}")
                    if st.button("Delete memory", key=f"del_memory_{row['id']}"):
                        image_path.unlink(missing_ok=True)
                        execute("DELETE FROM memories WHERE id=?", (row["id"],))
                        st.rerun()
    else:
        st.info("Your saved photos will appear here like a little digital scrapbook.")

# ---------- Affirmations ----------
elif page == "Affirmations":
    st.title("A little reminder, just for you 💌")
    st.write("Take what you need today.")
    import random
    if "affirmation" not in st.session_state:
        st.session_state.affirmation = random.choice(affirmations)
    st.markdown(f"<div class='mc-card' style='padding:36px;text-align:center'><div class='mc-kicker'>A note to self</div><h2 style='font-size:2rem'>{st.session_state.affirmation}</h2></div>", unsafe_allow_html=True)
    if st.button("Give me another one ✨"):
        st.session_state.affirmation = random.choice(affirmations)
        st.rerun()

st.sidebar.divider()
st.sidebar.caption("Made with ♡ for your main-character era.")

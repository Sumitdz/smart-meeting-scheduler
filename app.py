import streamlit as st
from datetime import datetime
from backend.chatHandler import fetch_chat_history, add_message
from backend.scheduler import detect_availability, propose_meeting_time, detect_meeting_intent
from backend.emailer import send_email
from database.db_config import get_connection

st.set_page_config(page_title="Smart Meeting Scheduler", layout="centered")
st.title("Group Chat + AI Meeting Scheduler")

#chat history
st.subheader("Group Chat")
chats = fetch_chat_history()
for c in chats:
    st.markdown(f"**{c['name']}**: {c['message']}  \n<sub>*{c['timestamp']}*</sub>", unsafe_allow_html=True)

#Message form
st.subheader("Send a Message")
with st.form("chat_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Message", height=100)
    submitted = st.form_submit_button("Send")

    if submitted:
        if name and email and message:
            conn = get_connection()
            cursor = conn.cursor()

            #Check if user exists
            cursor.execute("SELECT id FROM users WHERE name = %s", (name,))
            result = cursor.fetchone()

            if result:
                user_id = result[0]
            else:
                cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
                conn.commit()
                user_id = cursor.lastrowid

            add_message(user_id, message)
            conn.close()
            st.success("Message sent!")
            st.rerun()
        else:
            st.error("Please fill all fields.")

#Meeting scheduler
st.header("Schedule a Meeting")
if st.button("Schedule Meeting"):
    if not detect_meeting_intent(chats):
        st.warning("No scheduling intent found in the chat yet.")
    else:
        availability = detect_availability(chats)
        st.write("Detected Availability:", availability)

        time = propose_meeting_time(availability)
        if time:
            st.success(f"Meeting Scheduled at {time}")

            #Get emails from DB
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            emails = []
            missing_users = []

            for name in availability:
                cursor.execute("SELECT email FROM users WHERE name = %s", (name,))
                result = cursor.fetchone()
                if result and result.get("email"):
                    emails.append(result["email"])
                else:
                    missing_users.append(name)
            conn.close()

            if missing_users:
                st.warning(f"Emails not found for: {', '.join(missing_users)}. They won't receive invites.")

            participants = ', '.join(availability.keys())
            email_content = f"""
                <h2>Meeting Scheduled</h2>
                <p><strong>Time:</strong> {time}</p>
                <p><strong>Participants:</strong> {participants}</p>
                <p>Thank you!<br><em>Meeting Scheduler Bot</em></p>
            """

            send_email(
                to_emails=emails,
                subject=f"Meeting Scheduled at {time}",
                content=email_content
            )
        else:
            st.warning("Could not find a common time. Ask users to share availability.")

# AI Meeting Scheduler with Chat & Email Integration

This is a Streamlit-based group chat platform that intelligently detects participants' available times from conversation and schedules meetings. Email invites are automatically sent using **SendGrid**.

---

## Features

- Real-time group chat
- AI-powered availability detection
- Smart meeting time suggestion
- Email notifications using SendGrid
- MySQL database storage

---

## Project Structure

```
<pre>Meeting_Scheduler/
├── app.py
├── .env
├── requirements.txt
├── README.md
├── instructions.txt
├── instruction_run.txt
├── sampleChat.json
├── backend/
│   ├── chatHandler.py
│   ├── scheduler.py
│   └── emailer.py
└── database/
    └── db_config.py</pre>
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Meeting_Scheduler.git
cd Meeting_Scheduler
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up MySQL Database

Login to MySQL and run:

```sql
CREATE DATABASE meeting_db;
USE meeting_db;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255)
);

CREATE TABLE messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    message TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### 4. Configure `.env` File

Create a `.env` file with:

```
EMAIL=your_verified_email@gmail.com
SENDGRID_API_KEY=your_sendgrid_api_key
```

### 5. Update DB Config

Edit `database/db_config.py`:

```python
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="your_mysql_username",
        password="your_mysql_password",
        database="meeting_db"
    )
```

### 6. Run the App

```bash
streamlit run app.py
```

---

## Sample Chat Test

You can use `sampleChat.json` to simulate AI meeting scheduling logic.

---

## Email Notes (SendGrid)

- Make sure your email is verified in [SendGrid](https://app.sendgrid.com)
- Use the generated **API Key** in your `.env`
- All participants with registered emails will receive a calendar invite

### Check Spam Folder

> ⚠️ If you don't see the meeting email in your inbox, please check your **Spam** or **Promotions** tab in Gmail. Mark it as "Not Spam" to ensure delivery in the future.

---

## Resetting the App

To clear users or messages:

```sql
DELETE FROM messages;
DELETE FROM users;
```

---

## Author

Made by SUMIT JHA (221B401)

---

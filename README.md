# Smart School Management System (Powered by AI)

This is a modern web application system that manages educational project operations. 
It features an integrated AI agent (Google Gemini) that allows administrators to manage workshops, tutors, and students with natural language commands.

<img width="1635" height="818" alt="image" src="https://github.com/user-attachments/assets/acf227e2-ffb9-47a1-8a0f-8239bf55c4fd" />


## What does the agent do?

The agent acts as an autonomous database administrator.

Instead of manually clicking buttons to add or edit records, you type natural language commands (e.g., "Create a Python workshop next Friday with John"). 
The agent:

- Understands your intent using Google Gemini.
- Checks the database to see available tutors and existing schedules (RAG).
- Executes the code to actually create, update, or delete the workshop in your database (Function Calling).
- It turns English text into database actions.

<img width="1636" height="885" alt="image" src="https://github.com/user-attachments/assets/8040d766-c839-4162-9035-8c77397b1138" />


##  Key Features

### 🤖 AI Agent Integration (RAG + Function Calling)
- **Natural Language Management:** "Create a Python workshop next Friday with John."
- **Context Aware:** The AI knows the current roster and schedule (Retrieval-Augmented Generation).
- **Automated Actions:** The agent can create, update, and delete records autonomously.

### 🛠 Core Management (CRUD)
- **Workshops:** Create, schedule, and assign tutors to classes.
- **Students & Tutors:** Full directory management with profile views.
- **Enrollment Hub:** "Manage Class" dashboard to enroll students and track attendance.

## 💻 Tech Stack
- **Backend:** Python 3, Django 5
- **AI:** Google Gemini API (2.5 Flash Model)
- **Frontend:** Bootstrap 5, HTML5/CSS3
- **Database:** SQLite (Dev), scalable to PostgreSQL


# JWT Auth + RBAC API (FastAPI + SQLModel + PostgreSQL)

A RESTful API with JWT-based Authentication and Role-Based Access Control (RBAC), built using FastAPI and SQLModel with PostgreSQL.

---

## 🔧 Features

- ✅ User registration with hashed passwords (`bcrypt`)
- ✅ JWT login and token generation
- ✅ Role-based access (admin/user)
- ✅ Admins can perform full CRUD on projects
- ✅ Users can only read projects

---

## 📁 Tech Stack

- **FastAPI**
- **SQLModel**
- **PostgreSQL**
- **Passlib (bcrypt)**
- **python-jose** (JWT)
- **Uvicorn**

---

## 🛠 Installation

```bash
# Clone the repo
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

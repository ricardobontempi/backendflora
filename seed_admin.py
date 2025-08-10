import os
from dotenv import load_dotenv
from app.database import SessionLocal
from app.crud import get_user_by_email, create_user

def main():
  load_dotenv(os.path.join(os.path.dirname(__file__), "env", "backend", ".env"))
  email = os.getenv("ADMIN_EMAIL", "admin@florapura.com")
  password = os.getenv("ADMIN_PASSWORD", "admin123")
  db = SessionLocal()
  try:
    user = get_user_by_email(db, email)
    if user:
      print("[seed] Admin já existe:", email); return
    create_user(db, email=email, password=password, is_admin=True)
    print("[seed] Admin criado:", email)
  finally:
    db.close()

if __name__ == "__main__":
  main()

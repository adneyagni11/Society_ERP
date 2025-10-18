from app.database import engine, SessionLocal
from sqlalchemy import text

def test_engine_connection():
    try:
        with engine.connect() as conn:
            print("✅ Database engine connection successful!")
    except Exception as e:
        print("❌ Engine connection failed:", e)

def test_session():
    db = None
    try:
        db = SessionLocal()
        from sqlalchemy import text
        result = db.execute(text("SELECT 1 AS test"))
        print("✅ Session connected successfully:", result.fetchone())

        
    except Exception as e:
        print("❌ Session test failed:", e)
    finally:
        if db:
            db.close()
            print("🔒 Session closed")

if __name__ == "__main__":
    print("🔍 Testing SQLAlchemy database setup...")
    test_engine_connection()
    test_session()

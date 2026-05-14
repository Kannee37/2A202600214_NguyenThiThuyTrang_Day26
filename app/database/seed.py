import logging
from .connection import SessionLocal
from .models import User

logger = logging.getLogger(__name__)

def seed_database():
    """Create sample users automatically."""
    db = SessionLocal()
    
    # Check if we already have users
    if db.query(User).count() > 0:
        logger.info("Database already seeded.")
        db.close()
        return

    sample_users = [
        User(name="Alice Smith", age=28, email="alice@example.com"),
        User(name="Bob Jones", age=34, email="bob@example.com"),
        User(name="Charlie Brown", age=22, email="charlie@example.com"),
        User(name="Diana Prince", age=30, email="diana@example.com"),
        User(name="Evan Wright", age=45, email="evan@example.com")
    ]
    
    try:
        db.add_all(sample_users)
        db.commit()
        logger.info("Database seeded successfully with sample users.")
    except Exception as e:
        db.rollback()
        logger.error(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()

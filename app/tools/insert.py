import logging
from typing import Dict, Any
from sqlalchemy.exc import IntegrityError
from ..database.connection import SessionLocal
from ..database.models import User
from ..models.request_models import InsertUserRequest

logger = logging.getLogger(__name__)

def insert_user(name: str, age: int, email: str) -> Dict[str, Any]:
    """Insert a new user into the database."""
    db = SessionLocal()
    try:
        # Validate inputs
        request = InsertUserRequest(name=name, age=age, email=email)
        
        new_user = User(name=request.name, age=request.age, email=request.email)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        logger.info(f"Inserted user {request.email} successfully.")
        return {
            "error": False,
            "user": {
                "id": new_user.id,
                "name": new_user.name,
                "age": new_user.age,
                "email": new_user.email
            }
        }
    except IntegrityError:
        db.rollback()
        logger.error(f"Duplicate email found: {email}")
        return {
            "error": True,
            "message": "Email already exists."
        }
    except Exception as e:
        db.rollback()
        logger.error(f"Error in insert_user: {e}")
        return {
            "error": True,
            "message": str(e)
        }
    finally:
        db.close()

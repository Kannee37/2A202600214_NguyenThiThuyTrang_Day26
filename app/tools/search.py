import logging
from typing import Dict, Any, Optional
from ..database.connection import SessionLocal
from ..database.models import User
from ..models.request_models import SearchUserRequest

logger = logging.getLogger(__name__)

def search_users(name: Optional[str] = None, min_age: Optional[int] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
    """Search users by name, minimum age, or maximum age."""
    db = SessionLocal()
    try:
        # Validate inputs
        request = SearchUserRequest(name=name, min_age=min_age, max_age=max_age)
        
        query = db.query(User)
        
        if request.name:
            query = query.filter(User.name.ilike(f"%{request.name}%"))
        if request.min_age is not None:
            query = query.filter(User.age >= request.min_age)
        if request.max_age is not None:
            query = query.filter(User.age <= request.max_age)
            
        users = query.all()
        result = [
            {
                "id": u.id,
                "name": u.name,
                "age": u.age,
                "email": u.email
            }
            for u in users
        ]

        logger.info("Search users returned %s result(s).", len(result))
        return {
            "error": False,
            "count": len(result),
            "users": result
        }
    except Exception as e:
        logger.error(f"Error in search_users: {e}")
        return {
            "error": True,
            "message": str(e)
        }
    finally:
        db.close()

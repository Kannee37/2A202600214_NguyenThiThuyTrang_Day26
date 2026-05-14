import logging
from typing import Dict, Any
from sqlalchemy import func
from ..database.connection import SessionLocal
from ..database.models import User

logger = logging.getLogger(__name__)

def aggregate_users() -> Dict[str, Any]:
    """Aggregate statistics from database."""
    db = SessionLocal()
    try:
        total_users = db.query(func.count(User.id)).scalar() or 0
        
        if total_users == 0:
            logger.info("Aggregated users from an empty database.")
            return {
                "error": False,
                "total_users": 0,
                "average_age": 0.0,
                "min_age": 0,
                "max_age": 0
            }
            
        average_age = db.query(func.avg(User.age)).scalar() or 0.0
        min_age = db.query(func.min(User.age)).scalar() or 0
        max_age = db.query(func.max(User.age)).scalar() or 0

        logger.info("Aggregated statistics for %s user(s).", total_users)
        return {
            "error": False,
            "total_users": total_users,
            "average_age": round(float(average_age), 2),
            "min_age": min_age,
            "max_age": max_age
        }
    except Exception as e:
        logger.error(f"Error in aggregate_users: {e}")
        return {
            "error": True,
            "message": str(e)
        }
    finally:
        db.close()

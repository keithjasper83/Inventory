from sqlalchemy.orm import Session
from src.database import SessionLocal, engine
from src.models import Location, Category, User
from src.auth import auth_service
from src.config import settings
import os
import getpass
import sys
import logging

logger = logging.getLogger(__name__)

def seed_data():
    db = SessionLocal()
    try:
        # Check if initialized
        if db.query(Location).count() > 0:
            logger.info("Data already seeded.")
            return

        logger.info("Seeding locations...")
        locations = ["DESK", "WALL"] + [f"BOX-{i:02d}" for i in range(1, 8)]
        for name in locations:
            slug = name.lower().replace(" ", "-")
            loc = Location(name=name, slug=slug, path=f"/{slug}/")
            db.add(loc)

        logger.info("Seeding categories...")
        categories = ["Electronics", "Hardware", "Tools", "3D Printing", "Cables"]
        for name in categories:
            slug = name.lower().replace(" ", "-")
            cat = Category(name=name, slug=slug, schema={})
            db.add(cat)

        logger.info("\nCreating admin user...")
        # Check if admin exists
        if not db.query(User).filter(User.username == "admin").first():
            # Get admin password from environment or prompt
            admin_password = os.environ.get("ADMIN_PASSWORD")
            
            if not admin_password:
                # Interactive mode - prompt for password
                if sys.stdin.isatty():
                    logger.info("Please set a secure admin password.")
                    admin_password = getpass.getpass("Admin password: ")
                    confirm_password = getpass.getpass("Confirm password: ")
                    
                    if admin_password != confirm_password:
                        logger.error("ERROR: Passwords do not match!")
                        sys.exit(1)
                    
                    if len(admin_password) < 8:
                        logger.error("ERROR: Password must be at least 8 characters!")
                        sys.exit(1)
                else:
                    # Non-interactive mode (Docker) - require ADMIN_PASSWORD
                    logger.error("ERROR: ADMIN_PASSWORD environment variable must be set!")
                    logger.error("Set ADMIN_PASSWORD=your-secure-password in your environment.")
                    sys.exit(1)
            else:
                # Validate password from environment
                if len(admin_password) < 8:
                    print("ERROR: ADMIN_PASSWORD must be at least 8 characters!")
                    sys.exit(1)
            
            user = User(
                username="admin",
                password_hash=auth_service.get_password_hash(admin_password)
            )
            db.add(user)
            logger.info("✓ Admin user created")

        db.commit()
        logger.info("\nSeeding complete.")
        logger.info("\nIMPORTANT: Login with username 'admin' and the password you set.")
    except Exception as e:
        logger.error(f"Error seeding data: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    seed_data()

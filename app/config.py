"""Application settings.

Values are read from environment variables so that secrets are not hard-coded
in production. The defaults are only meant for local development and tests.
"""

import os

# SQLite file in the project folder. Can be changed to PostgreSQL later, e.g.
# DATABASE_URL=postgresql://user:password@localhost/car_rental
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./car_rental.db")

# Secret used to sign JWT tokens. ALWAYS override this outside of development.
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me-in-production-please")
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

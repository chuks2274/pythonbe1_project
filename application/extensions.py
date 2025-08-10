from flask_sqlalchemy import SQLAlchemy # Import SQLAlchemy to manage database operations
from flask_marshmallow import Marshmallow # Import Marshmallow to help with converting data to/from JSON
from flask_caching import Cache # Import Cache to speed up responses by storing results temporarily
from flask_limiter import Limiter # Import Limiter to limit how many requests a user can make (rate limiting)
from flask_limiter.util import get_remote_address # Import function to get user's IP address for rate limiting
from flask_migrate import Migrate # Import Migrate to help with database schema changes (migrations)


# Create SQLAlchemy DB instance
db = SQLAlchemy()

# Create Marshmallow instance
ma = Marshmallow()

# Create simple in-memory Cache instance
cache = Cache(config={'CACHE_TYPE': 'SimpleCache'})

# Create Limiter to limit users to 100 requests/hour by IP
limiter = Limiter(key_func=get_remote_address, default_limits=["100 per hour"])

# Create Migrate instance for DB migrations
migrate = Migrate()
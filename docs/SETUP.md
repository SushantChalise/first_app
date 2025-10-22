# Nepal Intelligence Platform - Setup Guide

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.11+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **PostgreSQL 15+** - [Download](https://www.postgresql.org/download/)
- **Redis 7+** - [Download](https://redis.io/download)
- **Docker & Docker Compose** (Optional but recommended) - [Download](https://www.docker.com/get-started)

## Quick Start with Docker

The easiest way to get started is using Docker Compose:

```bash
# Clone the repository
git clone <repository-url>
cd first_app

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

## Manual Setup

### Backend Setup

1. **Create virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Setup environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start PostgreSQL and Redis:**
   ```bash
   # Using Docker
   docker run -d --name nepal_postgres -p 5432:5432 -e POSTGRES_PASSWORD=postgres postgres:15
   docker run -d --name nepal_redis -p 6379:6379 redis:7-alpine

   # Or use your local installations
   ```

5. **Run database migrations:**
   ```bash
   alembic upgrade head
   ```

6. **Start the backend server:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

7. **Start Celery worker (in new terminal):**
   ```bash
   cd backend
   source venv/bin/activate
   celery -A app.tasks.celery_app worker --loglevel=info
   ```

8. **Start Celery beat (in new terminal):**
   ```bash
   cd backend
   source venv/bin/activate
   celery -A app.tasks.celery_app beat --loglevel=info
   ```

### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Setup environment variables:**
   ```bash
   cp .env.local .env.local
   # Edit if needed
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

4. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Database Setup

### Create Initial Admin User

```bash
# Using Python shell
cd backend
python

# In Python shell:
from app.core.database import AsyncSessionLocal
from app.models.user import User, UserRole, UserTier
from app.core.security import get_password_hash
import asyncio

async def create_admin():
    async with AsyncSessionLocal() as db:
        admin = User(
            email="admin@nepalintelligence.com",
            username="admin",
            hashed_password=get_password_hash("admin123"),
            full_name="Platform Admin",
            role=UserRole.ADMIN,
            tier=UserTier.ENTERPRISE,
            is_active=True,
            is_verified=True,
        )
        db.add(admin)
        await db.commit()
        print("Admin user created!")

asyncio.run(create_admin())
```

### Seed Initial Data

```bash
# Create some news sources
cd backend
python scripts/seed_news_sources.py

# This will populate the database with major Nepali news sources
```

## Development Workflow

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# With coverage
pytest --cov=app tests/
```

### Code Formatting

```bash
# Backend (Python)
pip install black isort
black app/
isort app/

# Frontend (TypeScript)
npm run lint
npm run format
```

### Database Migrations

```bash
# Create new migration
cd backend
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Troubleshooting

### Common Issues

**1. Database connection error:**
```bash
# Check if PostgreSQL is running
docker ps | grep postgres
# Or: pg_isready -h localhost -p 5432
```

**2. Redis connection error:**
```bash
# Check if Redis is running
docker ps | grep redis
# Or: redis-cli ping
```

**3. Port already in use:**
```bash
# Find process using port 8000
lsof -i :8000
# Kill process
kill -9 <PID>
```

**4. Module not found errors:**
```bash
# Reinstall dependencies
pip install -r requirements.txt
# Or: npm install
```

**5. Alembic migration errors:**
```bash
# Reset alembic
alembic stamp head
# Drop all tables and recreate
python -c "from app.core.database import init_db; import asyncio; asyncio.run(init_db())"
```

## Production Deployment

### Environment Variables

Ensure all production environment variables are set:

```bash
# Critical production settings
SECRET_KEY=<strong-random-key>
JWT_SECRET_KEY=<strong-random-key>
DEBUG=False
ENVIRONMENT=production
DATABASE_URL=postgresql+asyncpg://user:pass@host:port/db
REDIS_URL=redis://host:port/0
SENTRY_DSN=<your-sentry-dsn>
```

### Build for Production

```bash
# Backend
docker build -t nepal-intel-backend ./backend

# Frontend
cd frontend
npm run build
docker build -t nepal-intel-frontend .
```

### Using Docker Compose in Production

```bash
# Use production compose file
docker-compose -f docker-compose.prod.yml up -d

# Scale workers
docker-compose -f docker-compose.prod.yml up -d --scale celery_worker=4
```

## Monitoring

### Health Checks

- Backend health: http://localhost:8000/health
- Celery flower (task monitoring): http://localhost:5555

### Logs

```bash
# Docker logs
docker-compose logs -f backend
docker-compose logs -f celery_worker

# Application logs
tail -f backend/logs/app.log
```

## Next Steps

1. Review the [API Documentation](http://localhost:8000/docs)
2. Read the [Contributing Guide](./CONTRIBUTING.md)
3. Explore the [Architecture Documentation](./ARCHITECTURE.md)
4. Check out [Example Use Cases](./EXAMPLES.md)

## Support

For issues and questions:
- **GitHub Issues**: https://github.com/your-org/first_app/issues
- **Documentation**: https://docs.nepalintelligence.com
- **Email**: support@nepalintelligence.com

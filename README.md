# Nepal Intelligence Platform

Nepal's first comprehensive intelligence platform that transforms fragmented information into actionable insights through a multi-layered processing architecture.

## Overview

The Nepal Intelligence Platform serves primarily the Nepali diaspora (3.5 million) as paying customers while providing free tier access to domestic users. It processes information through six distinct layers:

1. **Aggregation Layer** - News, Data, and Intelligence from 150+ sources
2. **Analysis Engine** - Historical threading and pattern recognition
3. **Trust Scoring** - Multi-factor credibility assessment
4. **Public Sentiment** - Dynamic polling and consensus finding
5. **Influence Tracking** - Doers and expert identification
6. **Prediction Market** - Three-path scenario modeling

## Architecture

### Backend
- **API Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL 15+ (relational data)
- **Cache**: Redis 7+ (real-time features)
- **Task Queue**: Celery (background processing)
- **Search**: Elasticsearch (full-text search)
- **ML/NLP**: spaCy, transformers (analysis)

### Frontend
- **Web**: React 18 + Next.js 14
- **Mobile**: React Native (future)
- **State Management**: Redux Toolkit
- **UI Components**: Tailwind CSS + shadcn/ui

### Infrastructure
- **Containerization**: Docker + Docker Compose
- **Orchestration**: Kubernetes (production)
- **Monitoring**: Prometheus + Grafana
- **Logging**: ELK Stack

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Redis 7+
- Docker & Docker Compose

### Development Setup

```bash
# Clone the repository
git clone <repository-url>
cd first_app

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Database setup
docker-compose up -d postgres redis

# Run migrations
alembic upgrade head

# Start backend
uvicorn app.main:app --reload

# Frontend setup (in new terminal)
cd frontend
npm install
npm run dev
```

## Project Structure

```
first_app/
├── backend/
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Core configuration
│   │   ├── models/        # Database models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── services/      # Business logic
│   │   ├── tasks/         # Celery tasks
│   │   └── utils/         # Utility functions
│   ├── alembic/           # Database migrations
│   ├── tests/             # Backend tests
│   └── requirements.txt
├── frontend/
│   ├── components/        # React components
│   ├── pages/             # Next.js pages
│   ├── lib/               # Utilities
│   ├── styles/            # CSS/Tailwind
│   └── public/            # Static assets
├── scrapers/
│   ├── news/              # News aggregation
│   ├── government/        # Government data
│   └── social/            # Social media
├── ml/
│   ├── models/            # ML models
│   ├── training/          # Training scripts
│   └── inference/         # Inference pipelines
├── docs/                  # Documentation
├── docker-compose.yml
└── README.md
```

## Features (Phase 1 - Foundation)

### Implemented
- [x] Project architecture setup
- [x] Database models for core entities
- [x] Basic news aggregation
- [x] User authentication system
- [x] Trust scoring v1
- [x] REST API endpoints
- [x] Frontend application shell

### In Progress
- [ ] News source integration (20+ sources)
- [ ] Sentiment polling engine
- [ ] Real-time updates via WebSockets
- [ ] Admin dashboard

### Planned (Phase 2-4)
- [ ] Historical threading system
- [ ] Pattern recognition engine
- [ ] Prediction market
- [ ] Migration intelligence
- [ ] Diaspora features
- [ ] Expert identification
- [ ] Mobile applications

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# Integration tests
docker-compose -f docker-compose.test.yml up
```

## Deployment

```bash
# Build containers
docker-compose build

# Start services
docker-compose up -d

# View logs
docker-compose logs -f
```

## Contributing

This is a proprietary project. For development guidelines, see [CONTRIBUTING.md](./docs/CONTRIBUTING.md).

## License

Copyright © 2024 Nepal Intelligence Platform. All rights reserved.

## Support

For issues and questions:
- **Email**: support@nepalintelligence.com
- **Documentation**: https://docs.nepalintelligence.com
- **Status**: https://status.nepalintelligence.com

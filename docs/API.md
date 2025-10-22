# Nepal Intelligence Platform - API Documentation

## Base URL

```
Development: http://localhost:8000/api/v1
Production: https://api.nepalintelligence.com/api/v1
```

## Authentication

The API uses JWT (JSON Web Token) authentication.

### Register

```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "password123",
  "full_name": "Full Name",
  "country": "USA",
  "hometown": "Kathmandu",
  "district": "Kathmandu",
  "is_diaspora": true
}
```

### Login

```http
POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=your_username&password=your_password
```

Response:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "role": "free",
    "tier": "free",
    "is_diaspora": true,
    "trust_score": 50.0
  }
}
```

### Using Authentication

Include the access token in the Authorization header:

```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

## Endpoints

### News

#### Get News Events

```http
GET /api/v1/news/events?category=politics&limit=20&offset=0
```

Parameters:
- `category` (optional): Filter by category
- `district` (optional): Filter by district
- `limit` (default: 50, max: 100): Number of results
- `offset` (default: 0): Pagination offset

#### Get Single News Event

```http
GET /api/v1/news/events/{event_id}
```

#### Get Trending News

```http
GET /api/v1/news/trending?limit=10
```

### Predictions

#### Create Prediction

```http
POST /api/v1/predictions/
Authorization: Bearer {token}
Content-Type: application/json

{
  "question": "Will Nepal's GDP grow by more than 5% in 2024?",
  "description": "Prediction about economic growth",
  "category": "economy",
  "prediction_type": "binary",
  "closes_at": "2024-12-31T23:59:59Z",
  "outcomes": [
    {
      "title": "Yes, over 5% growth",
      "outcome_type": "positive"
    },
    {
      "title": "No, under 5% growth",
      "outcome_type": "negative"
    },
    {
      "title": "Around 4-5% growth",
      "outcome_type": "realistic"
    }
  ]
}
```

#### Get Predictions

```http
GET /api/v1/predictions/?status=active&limit=20
```

#### Vote on Prediction

```http
POST /api/v1/predictions/{prediction_id}/vote
Authorization: Bearer {token}
Content-Type: application/json

{
  "outcome_id": 1,
  "confidence": 75.0,
  "reasoning": "Based on current economic indicators..."
}
```

### Polls

#### Create Poll

```http
POST /api/v1/polls/
Authorization: Bearer {token}
Content-Type: application/json

{
  "question": "Should Nepal adopt a presidential system?",
  "poll_type": "deliberative",
  "closes_at": "2024-12-31T23:59:59Z",
  "category": "politics",
  "options": [
    {
      "text": "Yes, presidential system",
      "order": 1
    },
    {
      "text": "No, keep parliamentary",
      "order": 2
    },
    {
      "text": "Need more discussion",
      "order": 3
    }
  ]
}
```

#### Get Polls

```http
GET /api/v1/polls/?status=active&limit=20
```

#### Vote on Poll

```http
POST /api/v1/polls/{poll_id}/vote
Authorization: Bearer {token}
Content-Type: application/json

{
  "option_id": 1,
  "confidence": 100.0,
  "comment": "Optional comment"
}
```

### Users

#### Get Current User

```http
GET /api/v1/users/me
Authorization: Bearer {token}
```

#### Update Profile

```http
PUT /api/v1/users/me
Authorization: Bearer {token}
Content-Type: application/json

{
  "full_name": "Updated Name",
  "bio": "My bio",
  "timezone": "America/New_York"
}
```

## Response Format

### Success Response

```json
{
  "id": 1,
  "title": "News Title",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Error Response

```json
{
  "detail": "Error message here"
}
```

### Common HTTP Status Codes

- `200 OK`: Success
- `201 Created`: Resource created
- `400 Bad Request`: Invalid input
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `422 Unprocessable Entity`: Validation error
- `500 Internal Server Error`: Server error

## Rate Limiting

- **Free Tier**: 60 requests/minute, 1000 requests/hour
- **Premium Tier**: 120 requests/minute, 5000 requests/hour
- **Business Tier**: Unlimited

## Pagination

For endpoints that return lists:

```http
GET /api/v1/news/events?limit=20&offset=40
```

Response includes pagination info in headers:
- `X-Total-Count`: Total number of items
- `X-Page-Size`: Items per page
- `X-Page-Number`: Current page

## WebSocket Endpoints

### Real-time Updates

```javascript
const ws = new WebSocket('ws://localhost:8000/ws/updates?token=YOUR_TOKEN');

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Update:', data);
};
```

Events:
- `news_event`: New news article
- `prediction_update`: Prediction probability change
- `poll_result`: Poll results update

## Examples

### Complete User Flow

```javascript
// 1. Register
const registerResponse = await fetch('http://localhost:8000/api/v1/auth/register', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'user@example.com',
    username: 'username',
    password: 'password123'
  })
});

const { access_token } = await registerResponse.json();

// 2. Get news
const news = await fetch('http://localhost:8000/api/v1/news/events', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});

// 3. Vote on prediction
await fetch('http://localhost:8000/api/v1/predictions/1/vote', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${access_token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    outcome_id: 1,
    confidence: 80.0
  })
});
```

## Interactive Documentation

Visit http://localhost:8000/docs for interactive API documentation with Swagger UI.

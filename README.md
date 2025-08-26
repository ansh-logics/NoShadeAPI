# NoShadeAPI - AI-Powered Content Moderation

NoShadeAPI is an intelligent content moderation service that automatically filters toxic, spammy, and harmful comments on websites using AI analysis.

## Features

- **Automated Content Analysis**: AI-powered toxicity detection
- **Flexible Moderation Rules**: Customizable thresholds and actions
- **Real-time Processing**: Instant comment analysis and filtering
- **Admin Dashboard**: Web interface for managing moderation
- **User Management**: Track and block problematic users
- **API Integration**: Easy integration with any website

## Project Structure

```
NoShadeAPI/
├── backend/               # FastAPI backend
│   ├── models/           # Pydantic data models
│   ├── routes/           # API endpoints
│   ├── controller/       # Business logic controllers
│   ├── utils/            # Utility functions and AI analyzer
│   ├── middleware/       # CORS and rate limiting
│   ├── schema/           # Request/response schemas
│   └── main.py           # FastAPI application entry point
├── frontend/             # Next.js frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── lib/          # API integration
│   │   └── app/          # Next.js app router
│   └── package.json
├── requirements.txt      # Python dependencies
└── README.md
```

## Quick Start

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python -m venv NoShadeAPI_venv
source NoShadeAPI_venv/bin/activate  # On Windows: NoShadeAPI_venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r ../requirements.txt
```

4. Run the FastAPI server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000` with documentation at `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## API Usage

### 1. Create a Website

```bash
curl -X POST "http://localhost:8000/api/admin/websites" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "My Blog",
       "domain": "https://myblog.com",
       "owner_email": "admin@myblog.com"
     }'
```

### 2. Submit a Comment for Moderation

```bash
curl -X POST "http://localhost:8000/api/moderation/submit" \
     -H "Authorization: Bearer YOUR_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{
       "content": "This is a test comment",
       "user_id": "user123",
       "website_id": "website123"
     }'
```

### 3. Get Moderation Statistics

```bash
curl -X GET "http://localhost:8000/api/dashboard/stats" \
     -H "Authorization: Bearer YOUR_API_KEY"
```

## API Endpoints

### Moderation
- `POST /api/moderation/submit` - Submit comment for analysis
- `GET /api/moderation/pending` - Get pending comments
- `POST /api/moderation/approve` - Approve a comment
- `POST /api/moderation/reject` - Reject a comment

### Dashboard
- `GET /api/dashboard/stats` - Get moderation statistics
- `GET /api/dashboard/comments/recent` - Get recent comments
- `GET /api/dashboard/users/flagged` - Get flagged users
- `GET /api/dashboard/analytics` - Get moderation analytics

### Admin
- `POST /api/admin/websites` - Create website
- `GET /api/admin/websites/{id}` - Get website details
- `POST /api/admin/moderation-rules` - Create moderation rules
- `POST /api/admin/users` - Create user

## Configuration

### Moderation Rules

You can customize moderation behavior by creating rules:

```json
{
  "website_id": "your-website-id",
  "toxicity_threshold": 0.7,
  "auto_block_enabled": true,
  "auto_approve_threshold": 0.3,
  "action_for_high_toxicity": "auto_reject",
  "action_for_medium_toxicity": "require_review",
  "action_for_low_toxicity": "auto_approve"
}
```

### Toxicity Levels

- **Low** (0-30%): Generally safe content
- **Medium** (30-60%): Potentially problematic, requires review
- **High** (60-80%): Likely toxic, auto-reject recommended
- **Critical** (80-100%): Highly toxic, immediate action required

## Integration Example

Here's how to integrate NoShadeAPI into your website:

```javascript
// Submit comment for moderation
async function submitComment(content, userId) {
  const response = await fetch('http://localhost:8000/api/moderation/submit', {
    method: 'POST',
    headers: {
      'Authorization': 'Bearer YOUR_API_KEY',
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      content: content,
      user_id: userId,
      website_id: 'your-website-id'
    })
  });
  
  const result = await response.json();
  
  if (result.status === 'auto_approve') {
    // Display comment immediately
    displayComment(content);
  } else if (result.status === 'auto_reject') {
    // Show rejection message
    showError('Comment was rejected due to policy violation');
  } else {
    // Show pending review message
    showInfo('Comment is pending review');
  }
}
```

## Development

### Running Tests

Backend tests:
```bash
cd backend
python -m pytest
```

Frontend tests:
```bash
cd frontend
npm test
```

### Adding New Features

1. Backend: Add new routes in `routes/`, business logic in `controller/`, and models in `models/`
2. Frontend: Add new components in `src/components/` and API calls in `src/lib/api.ts`

## Deployment

### Backend Deployment

1. Set up production environment variables
2. Use a production WSGI server like Gunicorn:
```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend Deployment

1. Build the production version:
```bash
npm run build
```

2. Deploy to your preferred hosting platform (Vercel, Netlify, etc.)

## Environment Variables

### Backend
- `DATABASE_URL`: Database connection string (if using real database)
- `SECRET_KEY`: Secret key for JWT tokens
- `DEBUG`: Set to `false` in production

### Frontend
- `NEXT_PUBLIC_API_URL`: Backend API URL

## License

MIT License - see LICENSE file for details

## Support

For support and questions, please open an issue on GitHub or contact the development team.

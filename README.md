# 🤖 AI-Powered Autonomous Developer Assistant

A production-ready multi-agent system that simulates an autonomous developer workflow. The system breaks down user requests into structured steps, generates code, validates it, and refines the output through a pipeline of specialized AI agents.

## ✨ Features

- **Multi-Agent Architecture**: 4 specialized agents working in orchestrated pipeline

  - 🧠 **Planner Agent**: Breaks down requests into structured plans
  - 💻 **Executor Agent**: Generates code based on plans
  - ✅ **Validator Agent**: Validates code for syntax and completeness
  - 🔧 **Refiner Agent**: Improves and optimizes code

- **Real-time Agent Visualization**: Watch each agent's input and output as they process
- **Production-Ready Stack**: FastAPI + Next.js + Docker
- **Clean Architecture**: Modular, maintainable, and extensible code
- **Gemini API Integration**: Uses Google's latest LLM capabilities

## 🏗️ Architecture Overview

```
User Input
    ↓
┌─────────────────────────────────────────┐
│    Agent Orchestrator (FastAPI)         │
├─────────────────────────────────────────┤
│  1. Planner Agent → Creates Plan        │
│  2. Executor Agent → Generates Code     │
│  3. Validator Agent → Validates Output  │
│  4. Refiner Agent → Improves Code       │
└─────────────────────────────────────────┘
    ↓
Final Output + Agent Steps
    ↓
Next.js Frontend (Visual Dashboard)
```

## 📁 Project Structure

```
ai-agent/
├── backend/                          # FastAPI Backend
│   ├── app/
│   │   ├── main.py                  # FastAPI app entry point
│   │   ├── api/
│   │   │   └── routes.py            # API endpoints
│   │   ├── agents/
│   │   │   ├── planner.py           # Planner Agent
│   │   │   ├── executor.py          # Executor Agent
│   │   │   ├── validator.py         # Validator Agent
│   │   │   └── refiner.py           # Refiner Agent
│   │   ├── orchestrator/
│   │   │   └── agent_flow.py        # Orchestrator logic
│   │   ├── services/
│   │   │   └── gemini_service.py    # Gemini API wrapper
│   │   ├── models/
│   │   │   └── schemas.py           # Pydantic schemas
│   │   ├── utils/
│   │   │   └── prompts.py           # Prompt templates
│   │   └── config/
│   │       └── settings.py          # Configuration
│   ├── requirements.txt             # Python dependencies
│   ├── Dockerfile                   # Backend Docker image
│   └── .env.example                 # Example environment variables
│
├── frontend/                         # Next.js Frontend
│   ├── app/
│   │   ├── page.tsx                 # Main dashboard
│   │   ├── layout.tsx               # Root layout
│   │   ├── globals.css              # Global styles
│   │   ├── components/
│   │   │   ├── PromptInput.tsx      # Input component
│   │   │   ├── AgentSteps.tsx       # Agent steps visualization
│   │   │   └── OutputPanel.tsx      # Output display
│   │   └── lib/
│   │       └── api.ts               # API client
│   ├── package.json                 # NPM dependencies
│   ├── tsconfig.json                # TypeScript config
│   ├── tailwind.config.js           # Tailwind CSS config
│   ├── next.config.js               # Next.js config
│   ├── Dockerfile                   # Frontend Docker image
│   └── .env.local                   # Environment variables
│
├── docker-compose.yml               # Docker Compose configuration
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose (recommended)
- OR: Python 3.11+, Node.js 18+
- Google Gemini API Key ([Get it free](https://ai.google.dev/))

### Option 1: Docker Compose (Recommended)

#### 1. Setup environment variables

```bash
cd /path/to/ai-agent
cp backend/.env.example backend/.env
```

Edit `backend/.env` and add your Gemini API key:

```
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

#### 2. Build and run with Docker Compose

```bash
docker-compose up --build
```

This will:

- Build backend and frontend images
- Start FastAPI backend on `http://localhost:8000`
- Start Next.js frontend on `http://localhost:3000`

#### 3. Access the application

- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs (Swagger UI)

### Option 2: Manual Setup

#### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Copy environment file
cp .env.example .env
# Edit .env and add GEMINI_API_KEY

# Install dependencies
pip install -r requirements.txt

# Run the backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: `http://localhost:8000`

#### Frontend Setup

```bash
# In a new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Create environment file if needed
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Run development server
npm run dev
```

Frontend will be available at: `http://localhost:3000`

## 📖 API Documentation

### Health Check

```bash
curl http://localhost:8000/api/health
```

### Generate Code

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a Python function to validate email addresses",
    "context": "Use regex, handle edge cases"
  }'
```

### Response Format

```json
{
  "request_id": "a1b2c3d4",
  "steps": [
    {
      "agent": "planner",
      "input": "Create a Python function to validate email addresses",
      "output": "# Plan...",
      "timestamp": "2024-01-15T10:30:00",
      "status": "completed"
    },
    {
      "agent": "executor",
      "input": "# Plan...",
      "output": "def validate_email(email: str) -> bool:...",
      "timestamp": "2024-01-15T10:30:05",
      "status": "completed"
    },
    {
      "agent": "validator",
      "input": "def validate_email(email: str) -> bool:...",
      "output": "# Validation feedback...",
      "timestamp": "2024-01-15T10:30:10",
      "status": "completed"
    },
    {
      "agent": "refiner",
      "input": "# Validation feedback...",
      "output": "def validate_email(email: str) -> bool:...",
      "timestamp": "2024-01-15T10:30:15",
      "status": "completed"
    }
  ],
  "final_output": "def validate_email(email: str) -> bool:...",
  "total_duration": 15.2,
  "success": true
}
```

## 🧠 Agent Details

### Planner Agent

- **Role**: Analyzes the user request and creates a structured plan
- **Output**: Step-by-step approach to solving the problem
- **Temperature**: 0.7 (balanced creativity/consistency)

### Executor Agent

- **Role**: Generates complete, production-ready code
- **Input**: The plan from Planner
- **Output**: Full code implementation
- **Temperature**: 0.5 (focused on accuracy)

### Validator Agent

- **Role**: Validates code for syntax errors and completeness
- **Checks**:
  - Syntax correctness
  - Completeness against requirements
  - Code quality
  - Missing error handling
- **Output**: Detailed validation feedback
- **Temperature**: 0.3 (strict, logical)

### Refiner Agent

- **Role**: Improves code based on validation feedback
- **Triggers**: Only if Validator finds issues
- **Output**: Refined, production-ready code
- **Temperature**: 0.4 (focused improvement)

## 🔧 Configuration

### Backend Configuration (`backend/app/config/settings.py`)

| Variable         | Default            | Description                      |
| ---------------- | ------------------ | -------------------------------- |
| `GEMINI_API_KEY` | -                  | Google Gemini API key (required) |
| `DEBUG`          | `false`            | Debug mode                       |
| `LOG_LEVEL`      | `INFO`             | Logging level                    |
| `HOST`           | `0.0.0.0`          | Server host                      |
| `PORT`           | `8000`             | Server port                      |
| `MODEL_NAME`     | `gemini-1.5-flash` | LLM model to use                 |
| `TEMPERATURE`    | `0.7`              | Default LLM temperature          |
| `MAX_TOKENS`     | `4096`             | Max output tokens                |

### Frontend Configuration

| Variable              | Default                 | Description     |
| --------------------- | ----------------------- | --------------- |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` | Backend API URL |

## 🐳 Docker Commands

```bash
# Build images
docker-compose build

# Start services
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Remove volumes
docker-compose down -v
```

## 🧪 Testing the System

### Curl Example

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a Python function that checks if a string is a palindrome"
  }'
```

### Python Example

```python
import requests

response = requests.post(
    "http://localhost:8000/api/generate",
    json={
        "prompt": "Create a REST API endpoint in FastAPI for user authentication",
        "context": "Use JWT tokens and SQLAlchemy"
    }
)

result = response.json()
print(f"Request ID: {result['request_id']}")
print(f"Final Output:\n{result['final_output']}")
```

### JavaScript Example

```javascript
const response = await fetch("http://localhost:8000/api/generate", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    prompt: "Create a React component for a todo list",
  }),
});

const result = await response.json();
console.log(result.final_output);
```

## 📊 Development Workflow

### Backend Development

```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development

```bash
cd frontend
npm run dev
# Navigate to http://localhost:3000
```

### Real-time Changes

- **Backend**: Auto-reloads with `--reload` flag
- **Frontend**: Hot-reloads automatically during `npm run dev`

## 🔐 Security Considerations

1. **API Keys**: Never commit `.env` files with real API keys
2. **CORS**: Configure allowed origins in `CORS_ORIGINS`
3. **Rate Limiting**: Consider adding rate limiting for production
4. **Input Validation**: Pydantic validates all incoming requests
5. **Environment Variables**: Use `.env` files, never hardcode secrets

## 🚀 Production Deployment

### Using Docker Compose

```bash
# Set production environment variables
export GEMINI_API_KEY=your_key_here
export DEBUG=false
export LOG_LEVEL=WARNING

# Run with production settings
docker-compose -f docker-compose.yml up -d
```

### Using Kubernetes (example)

See `k8s/` directory for Kubernetes manifests (if available)

### Environment Variables for Production

```bash
GEMINI_API_KEY=your_production_key
DEBUG=false
LOG_LEVEL=WARNING
HOST=0.0.0.0
PORT=8000
CORS_ORIGINS=["https://yourdomain.com"]
```

## 📝 Logging

Logs are configurable via `LOG_LEVEL`:

- `DEBUG`: Detailed information for debugging
- `INFO`: General informational messages
- `WARNING`: Warning messages only
- `ERROR`: Error messages only

View logs:

```bash
# Docker Compose
docker-compose logs -f backend
docker-compose logs -f frontend

# Systemd/Manual
tail -f app.log
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🔗 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Google Gemini API](https://ai.google.dev/)
- [Docker Documentation](https://docs.docker.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## 🆘 Troubleshooting

### Backend Connection Failed

- Check if backend is running on `http://localhost:8000`
- Verify `GEMINI_API_KEY` is set correctly
- Check logs: `docker-compose logs backend`

### CORS Errors

- Update `CORS_ORIGINS` in `backend/app/config/settings.py`
- Ensure frontend URL is in the allowed origins list

### Out of Memory

- Reduce `MAX_TOKENS` in settings
- Increase system memory or use a more powerful machine

### API Timeout

- Increase timeout values in `frontend/app/lib/api.ts`
- Check Gemini API status
- Verify internet connection

## 📧 Support

For issues, questions, or suggestions, open an issue on GitHub.

---

**Made with ❤️ using FastAPI, Next.js, and Google Gemini API**

# 🚀 Setup & Installation Guide

This guide provides step-by-step instructions to get the AI Autonomous Developer Assistant running on your machine.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Get API Key](#get-api-key)
3. [Docker Setup (Recommended)](#docker-setup-recommended)
4. [Manual Setup](#manual-setup)
5. [Verification](#verification)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Choose one of the following setups:

### Option A: Docker Setup (Easiest)

- Docker Desktop: https://www.docker.com/products/docker-desktop
- Docker Compose (usually included)

### Option B: Manual Setup

- **Python**: 3.11 or higher

  - macOS: `brew install python3.11`
  - Ubuntu: `sudo apt-get install python3.11`
  - Windows: Download from https://www.python.org/

- **Node.js**: 18 or higher
  - macOS: `brew install node@18`
  - Ubuntu: `curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash - && sudo apt-get install -y nodejs`
  - Windows: Download from https://nodejs.org/

---

## Get API Key

### Step 1: Visit Google AI Studio

Go to: https://ai.google.dev/

### Step 2: Get a Free API Key

- Click "Get API Key" button
- Create a new API key or use an existing one
- Copy the API key (you'll need it next)

### Step 3: Save for Later

Keep this key safe - you'll need it for environment setup.

---

## Docker Setup (Recommended)

### Step 1: Clone/Download the Project

```bash
cd /path/to/ai-agent
```

### Step 2: Setup Environment File

```bash
# Copy the example environment file
cp backend/.env.example backend/.env

# Edit and add your API key
# macOS/Linux:
nano backend/.env

# Replace 'your_gemini_api_key_here' with your actual API key
GEMINI_API_KEY=sk-...your_actual_key...
```

### Step 3: Build & Run

```bash
# Build and start all services
docker-compose up --build

# Output should show:
# ai-agent-backend  | INFO:     Uvicorn running on http://0.0.0.0:8000
# ai-agent-frontend | ready started server on 0.0.0.0:3000, url: http://localhost:3000
```

### Step 4: Access the Application

- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/health

### Step 5: Stop the Application

```bash
# In the same terminal:
# Press Ctrl+C

# Or in another terminal:
docker-compose down
```

---

## Manual Setup

### Backend Setup

#### Step 1: Navigate to Backend Directory

```bash
cd backend
```

#### Step 2: Create Python Virtual Environment

```bash
# macOS/Linux:
python3.11 -m venv venv
source venv/bin/activate

# Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1

# Windows (Command Prompt):
python -m venv venv
venv\Scripts\activate
```

#### Step 3: Setup Environment

```bash
# Copy example file
cp .env.example .env

# Edit .env file and add your GEMINI_API_KEY
# On macOS/Linux:
nano .env
# On Windows, use Notepad or any text editor

# Should look like:
# GEMINI_API_KEY=sk-...actual_key...
# DEBUG=true
# LOG_LEVEL=INFO
```

#### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 5: Run Backend

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

**Keep this terminal open** and open a new terminal for frontend setup.

### Frontend Setup

#### Step 1: Open New Terminal and Navigate

```bash
cd frontend
```

#### Step 2: Setup Environment

```bash
# Create environment file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Verify it's created
cat .env.local  # macOS/Linux
# or
type .env.local  # Windows
```

#### Step 3: Install Dependencies

```bash
npm install
```

#### Step 4: Run Frontend

```bash
npm run dev
```

You should see:

```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

#### Step 5: Access Application

Open http://localhost:3000 in your browser

---

## Verification

### Test Backend Connection

#### Using Browser

Visit: http://localhost:8000/api/health

Should return:

```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

#### Using Curl

```bash
curl http://localhost:8000/api/health
```

### Test API with Curl

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Write a simple Python function to add two numbers"
  }'
```

Should return a response with multiple agent steps.

### Test Frontend

1. Open http://localhost:3000
2. Check "✓ Connected" indicator (green)
3. Enter a prompt: `Create a Python function to check if a number is prime`
4. Click "Generate Code"
5. Watch as each agent processes your request
6. See the final code output

---

## Troubleshooting

### Issue: "GEMINI_API_KEY is not set"

**Solution:**

```bash
# Check if .env file exists
ls -la backend/.env

# Check if it has content
cat backend/.env

# Make sure GEMINI_API_KEY line is not commented (no # at start)
GEMINI_API_KEY=sk-...your_key...
```

### Issue: "Backend connection refused"

**Solution:**

- Make sure backend is running on port 8000
- Check logs: `docker-compose logs backend`
- Verify no other service is using port 8000
- Try: `lsof -i :8000` (macOS/Linux)

### Issue: "Frontend can't connect to backend"

**Solution:**

- Check `.env.local` in frontend directory
- Ensure `NEXT_PUBLIC_API_URL=http://localhost:8000`
- Restart frontend: Stop and run `npm run dev` again

### Issue: Docker build fails

**Solution:**

```bash
# Clean up Docker
docker-compose down
docker system prune -a

# Try building again
docker-compose up --build
```

### Issue: Port already in use

**Solution:**

```bash
# On macOS/Linux, find process using port:
lsof -i :3000     # Frontend
lsof -i :8000     # Backend

# Kill process (replace PID):
kill -9 <PID>

# Then restart services
```

### Issue: "ModuleNotFoundError" in backend

**Solution:**

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
.\venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "npm: command not found"

**Solution:**

```bash
# Check Node.js installation
node --version
npm --version

# If not installed:
# macOS: brew install node@18
# Ubuntu: sudo apt-get install nodejs
# Windows: Download from https://nodejs.org/
```

### Issue: Template Error "NEXT_PUBLIC_API_URL"

**Solution:**

```bash
# Create .env.local in frontend directory
cd frontend
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Restart frontend development server
npm run dev
```

---

## Next Steps

1. **Read the main README**: `../README.md`
2. **Explore API Docs**: http://localhost:8000/docs
3. **Test with different prompts**: Try various code generation requests
4. **Review Architecture**: Check agent designs in `backend/app/agents/`
5. **Customize Prompts**: Edit `backend/app/utils/prompts.py`

## Common Prompts to Try

```
1. "Create a Python function to validate email addresses"
2. "Write a REST API endpoint in FastAPI for user registration"
3. "Create a React component for a todo list with add/delete functionality"
4. "Write a JavaScript function to calculate Fibonacci numbers"
5. "Create a database schema for a blog with posts, comments, and users"
```

---

## Getting Help

- Check logs: `docker-compose logs -f`
- Review README.md for details
- Check API docs at http://localhost:8000/docs
- Look at example API calls in README.md

**Happy coding! 🚀**

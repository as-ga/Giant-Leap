# 🧪 Testing & Verification Guide

Complete guide to test and verify the AI Autonomous Developer Assistant system.

---

## Table of Contents

1. [Pre-Flight Checks](#pre-flight-checks)
2. [Backend Verification](#backend-verification)
3. [Frontend Verification](#frontend-verification)
4. [Integration Tests](#integration-tests)
5. [Performance Testing](#performance-testing)
6. [Troubleshooting](#troubleshooting)

---

## Pre-Flight Checks

### Check Prerequisites

```bash
# Check Python version
python3 --version  # Should be 3.11+
# or
python3.11 --version

# Check Node.js version
node --version  # Should be 18+
npm --version

# Check Docker
docker --version
docker-compose --version

# Check API Key
echo $GEMINI_API_KEY  # Should not be empty
```

### Check File Structure

```bash
cd /path/to/ai-agent

# Verify key files exist
test -f backend/app/main.py && echo "✓ Backend main.py"
test -f frontend/app/page.tsx && echo "✓ Frontend page.tsx"
test -f docker-compose.yml && echo "✓ Docker Compose"
test -f backend/.env && echo "✓ Backend .env" || echo "✗ Missing backend/.env"
```

---

## Backend Verification

### 1. Test API Health Check

#### Using curl

```bash
curl http://localhost:8000/api/health

# Expected response:
# {"status":"healthy","version":"1.0.0"}
```

#### Using Python

```python
import requests
response = requests.get('http://localhost:8000/api/health')
print(response.json())
# Output: {'status': 'healthy', 'version': '1.0.0'}
```

### 2. Test Backend Startup

```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**

```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

**Error Troubleshooting:**

```
Error: ModuleNotFoundError: No module named 'fastapi'
Solution: pip install -r requirements.txt

Error: GEMINI_API_KEY error
Solution: Check .env file has valid API key

Error: Port 8000 already in use
Solution: Use different port: --port 9000
```

### 3. Test API Endpoint

#### Simple Request

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Write a hello world function in Python"}'
```

**Expected Response:**

```json
{
  "request_id": "a1b2c3d4",
  "steps": [
    {
      "agent": "planner",
      "input": "Write a hello world function in Python",
      "output": "# Plan content...",
      "timestamp": "2024-01-15T10:30:00",
      "status": "completed"
    }
    // ... more steps
  ],
  "final_output": "def hello_world():...",
  "total_duration": 15.3,
  "success": true
}
```

#### Request with Context

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a function to validate emails",
    "context": "Use regex, handle international domains"
  }'
```

### 4. Test API Documentation

Visit: http://localhost:8000/docs

**Should display:**

- Swagger UI interface
- Endpoints: /api/health, /api/generate
- Request/response schemas
- "Try it out" feature for testing

### 5. Test Agent Imports

```bash
cd backend
source venv/bin/activate

# Test importing agents
python -c "from app.agents.planner import PlannerAgent; print('✓ Planner imports')"
python -c "from app.agents.executor import ExecutorAgent; print('✓ Executor imports')"
python -c "from app.agents.validator import ValidatorAgent; print('✓ Validator imports')"
python -c "from app.agents.refiner import RefinerAgent; print('✓ Refiner imports')"
python -c "from app.orchestrator.agent_flow import AgentOrchestrator; print('✓ Orchestrator imports')"
```

### 6. Test Configuration

```bash
cd backend
python -c "
from app.config.settings import settings
print(f'Model: {settings.MODEL_NAME}')
print(f'Temperature: {settings.TEMPERATURE}')
print(f'Max Tokens: {settings.MAX_TOKENS}')
print(f'Debug: {settings.DEBUG}')
print(f'✓ Configuration loaded correctly')
"
```

---

## Frontend Verification

### 1. Test Frontend Build

```bash
cd frontend

# Install dependencies
npm install

# Build the project
npm run build

# Expected: No errors, .next directory created
ls -la .next && echo "✓ Build successful"
```

### 2. Test Frontend Development Server

```bash
cd frontend
npm run dev

# Expected output:
# ▲ Next.js 14.0.0
# - Local:        http://localhost:3000
# - Environments: .env.local
```

### 3. Test Frontend in Browser

1. **Open**: http://localhost:3000
2. **Should see**:

   - Header: "🤖 AI Autonomous Developer Assistant"
   - Connection status (green checkmark or red X)
   - Input section
   - Agent steps area
   - Output panel

3. **Test Input Component**:

   - Type text in prompt field
   - Should enable "Generate Code" button
   - Click "Add Context" should show context field

4. **Test Error State**:
   - Clear all text
   - Button should be disabled (grayed out)

### 4. Test Component Rendering

```bash
# In browser console (F12 → Console):

// Check React is loaded
console.log(typeof React !== 'undefined' ? '✓ React loaded' : '✗ React not found')

// Check page title
console.log(document.title === 'AI Autonomous Developer Assistant' ? '✓ Title correct' : '✗ Title wrong')

// Check API URL
console.log(process.env.NEXT_PUBLIC_API_URL ? '✓ API URL set' : '✗ API URL not found')
```

### 5. Test TypeScript Compilation

```bash
cd frontend

# Check for any TypeScript errors
npx tsc --noEmit

# Should output: No errors if successful
```

---

## Integration Tests

### Full System Test - Docker Compose

```bash
cd /path/to/ai-agent

# 1. Start services
docker-compose up --build

# 2. Wait for startup (20-30 seconds)
# 3. Check logs for "ready" messages
docker-compose logs frontend | grep "ready"
docker-compose logs backend | grep "Uvicorn running"
```

### Full System Test - Manual

#### Terminal 1: Backend

```bash
cd backend
source venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Wait for: "Application startup complete"
```

#### Terminal 2: Frontend

```bash
cd frontend
npm run dev

# Wait for: "ready started server on 0.0.0.0:3000"
```

#### Terminal 3: Test

```bash
# Check backend
curl http://localhost:8000/api/health
# Should return: {"status":"healthy","version":"1.0.0"}

# Check frontend loads
curl http://localhost:3000
# Should return HTML with "AI Autonomous Developer Assistant"
```

### End-to-End Usage Test

1. **Open**: http://localhost:3000
2. **Enter Prompt**: `Create a Python function to check if a number is prime`
3. **Click**: "Generate Code"
4. **Watch for**:
   - Loading spinner appears
   - Each agent step appears one by one
   - 4 agent cards appear (Planner → Executor → Validator → Refiner)
   - Final output displays in OutputPanel
   - "✓ Connected" indicator in header
5. **Verify**:
   - Step timestamps increase
   - Input/output are visible
   - Final code is working Python
   - Can click "Copy" to copy output

### Agent Pipeline Test

```bash
# Test individual agent execution
cd backend
python -c "
from app.agents.planner import PlannerAgent
planner = PlannerAgent()
plan = planner.create_plan('Create a function to reverse a string')
print('PLANNER OUTPUT:')
print(plan)
"
```

---

## Performance Testing

### 1. Measure Response Time

```bash
# Time a full request
time curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Create a simple Python function"}'

# Should complete in 10-20 seconds
```

### 2. Check Memory Usage

```bash
# While backend is running
docker stats ai-agent-backend

# Or for manual run
top -p $(pgrep -f uvicorn)
```

### 3. Load Test with Multiple Requests

```bash
# Sequential requests
for i in {1..3}; do
  echo "Request $i..."
  curl -X POST http://localhost:8000/api/generate \
    -H "Content-Type: application/json" \
    -d "{\"prompt\": \"Create function $i\"}"
  echo ""
done
```

### 4. Check Token Usage

From API response, check these fields:

```json
{
  "final_output": "...", // Check length
  "steps": [
    /* 4 steps */
  ] // Should have 4 elements
}
```

---

## Troubleshooting

### Backend Issues

#### Issue: Port 8000 Already in Use

```bash
# Find process using port
lsof -i :8000

# Kill it (replace PID)
kill -9 <PID>

# Or use different port
python -m uvicorn app.main:app --reload --port 9000
```

#### Issue: GEMINI_API_KEY Error

```bash
# Check if .env exists and has key
cat backend/.env | grep GEMINI_API_KEY

# Should show: GEMINI_API_KEY=sk-...

# If missing:
cp backend/.env.example backend/.env
# Edit and add your API key
```

#### Issue: ModuleNotFoundError

```bash
# Check virtual environment is activated
which python  # Should show venv path

# If not, activate it
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue: No Response from API

```bash
# Check if backend is running
curl http://localhost:8000/api/health

# Check logs
docker-compose logs backend
# or
tail -f backend.log
```

### Frontend Issues

#### Issue: Page Doesn't Load

```bash
# Check frontend is running
curl http://localhost:3000

# Check console for errors (F12)
# Common issues:
# - .env.local missing → create it
# - API_URL wrong → check .env.local
# - npm dependencies → run npm install
```

#### Issue: API Connection Error

```bash
# Verify backend is running
curl http://localhost:8000/api/health

# Check .env.local has correct URL
cat frontend/.env.local
# Should show: NEXT_PUBLIC_API_URL=http://localhost:8000

# Clear browser cache (Ctrl+Shift+Delete)
```

#### Issue: Slow Page Load

```bash
# Check npm build
npm run build

# Check for console errors
# Press F12 → Network tab
# Look for failed requests

# Restart dev server
npm run dev
```

### Docker Issues

#### Issue: Docker Build Fails

```bash
# Clean Docker
docker-compose down -v
docker system prune -a

# Rebuild with output
docker-compose up --build

# Check specific service
docker-compose logs backend
docker-compose logs frontend
```

#### Issue: Services Don't Start

```bash
# Check docker-compose syntax
docker-compose config

# Watch startup logs
docker-compose up

# Check individual service
docker-compose up backend
```

#### Issue: Port Conflicts

```bash
# Edit docker-compose.yml
# Change port mappings:
# ports:
#   - "4000:3000"  # frontend
#   - "9000:8000"  # backend

# Restart
docker-compose up --build
```

---

## Validation Checklist

### Backend ✓

- [ ] Python 3.11+ installed
- [ ] Virtual environment created and activated
- [ ] requirements.txt installed
- [ ] .env file with GEMINI_API_KEY
- [ ] Can import all agent modules
- [ ] uvicorn starts without errors
- [ ] /api/health returns 200
- [ ] /api/generate accepts POST requests
- [ ] Logs show agent execution steps
- [ ] Response includes all 4 agent steps

### Frontend ✓

- [ ] Node.js 18+ installed
- [ ] npm install completes
- [ ] .env.local created
- [ ] npm run dev starts without errors
- [ ] Page loads at http://localhost:3000
- [ ] Header displays correctly
- [ ] Input component renders
- [ ] Buttons are clickable
- [ ] Connection status shows
- [ ] TypeScript compiles without errors

### Integration ✓

- [ ] Backend and frontend running simultaneously
- [ ] Frontend can reach backend API
- [ ] Can submit prompt from UI
- [ ] Agents execute in sequence
- [ ] Response displays in UI with all steps
- [ ] Output can be copied
- [ ] No console errors in browser
- [ ] No 500 errors in backend logs

### Docker ✓

- [ ] docker-compose.yml is valid
- [ ] Builds without errors
- [ ] Both services start correctly
- [ ] Services can communicate
- [ ] Health checks pass
- [ ] Logs are accessible
- [ ] Can stop with docker-compose down
- [ ] Can restart with docker-compose up

---

## Test Scenarios

### Scenario 1: Simple Code Generation

```
Prompt: "Create a Python function to add two numbers"
Expected: 4 agent steps, final code with add function
Time: ~10 seconds
```

### Scenario 2: Complex Request

```
Prompt: "Create a REST API endpoint in FastAPI for user authentication"
Context: "Use JWT tokens, SQLAlchemy ORM, Pydantic validation"
Expected: Detailed plan, complete API code, validation feedback
Time: ~15 seconds
```

### Scenario 3: Multi-language

```
Prompt: "Create a React component for a todo list"
Expected: JavaScript/TSX code with add, delete, display logic
Time: ~12 seconds
```

### Scenario 4: Error Recovery

```
Prompt: "Create a buggy function"
Expected: Validator finds issues, Refiner improves code
Time: ~15 seconds
```

---

## Success Indicators

### Backend Working

- ✓ No errors in logs
- ✓ /api/health responds quickly
- ✓ Each agent step takes 2-5 seconds
- ✓ Total response in 10-20 seconds
- ✓ Response includes all steps

### Frontend Working

- ✓ Page loads instantly
- ✓ Connection status shows green
- ✓ Input accepts text
- ✓ Button enables/disables appropriately
- ✓ Steps display with colors and data

### System Working

- ✓ Can submit from UI
- ✓ Agents execute in order
- ✓ Output displays correctly
- ✓ Can copy output
- ✓ No errors in browser console
- ✓ No errors in backend logs

---

## Advanced Testing

### Test with API Tools

#### Using Postman

1. Create new POST request
2. URL: `http://localhost:8000/api/generate`
3. Body (raw JSON):

```json
{
  "prompt": "Create a function",
  "context": "Optional context"
}
```

4. Send and check response

#### Using Thunder Client

Similar to Postman, create POST request with same URL and body

#### Using HTTPie

```bash
http POST http://localhost:8000/api/generate \
  prompt="Create a function" \
  context="With error handling"
```

### Test Response Structure

```bash
# Save response to file
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Test"}' > response.json

# Validate JSON
python -m json.tool response.json

# Check required fields
python -c "
import json
with open('response.json') as f:
    data = json.load(f)
    print('request_id:', data.get('request_id'))
    print('steps count:', len(data.get('steps', [])))
    print('steps:', [s['agent'] for s in data.get('steps', [])])
    print('success:', data.get('success'))
"
```

---

## Logging Review

### Backend Logs

```bash
# Docker logs
docker-compose logs backend

# Check for patterns
docker-compose logs backend | grep -i "error"
docker-compose logs backend | grep -i "planner"
docker-compose logs backend | grep -i "executor"
```

### Frontend Logs

```bash
# Browser console (F12)
# Look for:
# - No red errors
# - API calls in Network tab
# - Response status 200

# Terminal output (npm run dev)
# Check for
# - No compilation errors
# - "ready started server"
```

---

## Performance Baseline

### Expected Times

- Health check: <1 second
- Full pipeline: 10-20 seconds
- Per agent: 2-5 seconds
- Network latency: 0.5-1 second

### Expected Resource Usage

- Backend: 100-200MB RAM
- Frontend: 50-100MB RAM
- CPU: <10% average
- Network: <5MB per request

---

**All tests should pass before considering system ready for production!** ✓

---

**Questions?** Check logs, read ARCHITECTURE.md, or review error messages carefully.

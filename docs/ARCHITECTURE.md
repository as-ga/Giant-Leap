# 🏗️ Architecture & Development Guide

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interface (Next.js)              │
│  PromptInput | AgentSteps Visualization | OutputPanel   │
└────────────────────────┬────────────────────────────────┘
                         │ HTTP/REST
┌────────────────────────▼────────────────────────────────┐
│              FastAPI Backend (Python)                   │
│                                                         │
│  ┌──────────────────────────────────────────────────┐   │
│  │         Agent Orchestrator                       │   │
│  │  - Manages agent pipeline execution              │   │
│  │  - Passes data between agents                    │   │
│  │  - Handles error management                      │   │
│  └──────────────────────────────────────────────────┘   │
│           ▲           ▲           ▲           ▲         │
│           │           │           │           │         │
│  ┌────────┴──┐ ┌──────┴────┐ ┌────┴──────┐ ┌──┴───────┐ │
│  │ Planner   │ │ Executor  │ │ Validator │ │ Refiner  │ │
│  │ Agent     │ │ Agent     │ │ Agent     │ │ Agent    │ │
│  └─────┬─────┘ └───┬───────┘ └────┬──────┘ └──┬───────┘ │
|        |           │              │           │         │
│        ▼           ▼              ▼           ▼         │
│  ┌──────────────────────────────────────────────────┐   │
│  │         Gemini LLM Service Layer                 │   │
│  │  - Handles API communication                     │   │
│  │  - Manages prompts and temperature               │   │
│  │  - Error handling and retries                    │   │
│  └──────────────────────────────────────────────────┘   │
└───────────────────────┬─────────────────────────────────┘
                        │
                        ▼
                ┌───────────────────┐
                │ Google Gemini API │
                └───────────────────┘
```

## Agent Pipeline Flow

### Execution Flow

```
1. USER INPUT
   ↓
2. PLANNER AGENT
   Input: User request
   Output: Structured plan with steps
   Prompt: Break down into 3-5 actionable steps
   ↓
3. EXECUTOR AGENT
   Input: Plan from Planner
   Output: Generated code
   Prompt: Implement the plan with production-ready code
   ↓
4. VALIDATOR AGENT
   Input: Generated code
   Output: Validation feedback
   Checks: Syntax, completeness, quality issues
   ↓
5. REFINER AGENT (Conditional)
   Input: Code + Validation feedback
   Output: Improved code
   Trigger: Only if issues were found
   ↓
6. FINAL OUTPUT
   All agent steps + final code
```

## Backend Architecture

### Directory Structure Explained

```
backend/
├── app/
│   ├── main.py              # FastAPI app setup, middleware, routes
│   ├── api/
│   │   └── routes.py        # API endpoints (/health, /generate)
│   ├── agents/              # Individual agent implementations
│   │   ├── planner.py       # PlannerAgent class
│   │   ├── executor.py      # ExecutorAgent class
│   │   ├── validator.py     # ValidatorAgent class
│   │   └── refiner.py       # RefinerAgent class
│   ├── orchestrator/        # Pipeline orchestration
│   │   └── agent_flow.py    # AgentOrchestrator class
│   ├── services/            # External service integrations
│   │   └── gemini_service.py  # GeminiService class
│   ├── models/              # Data models
│   │   └── schemas.py       # Pydantic schemas for validation
│   ├── utils/               # Utility functions
│   │   └── prompts.py       # Prompt templates for agents
│   └── config/              # Configuration management
│       └── settings.py      # Settings class with env vars
├── requirements.txt         # Python dependencies
└── Dockerfile              # Docker configuration
```

### Key Classes & Responsibilities

#### `app/main.py` - FastAPI Application

```python
# Responsibilities:
- Create FastAPI instance
- Setup CORS middleware
- Configure logging
- Include API routes
- Health check endpoint
```

#### `app/api/routes.py` - API Routes

```python
# Endpoints:
- GET /api/health              → Health check
- POST /api/generate           → Code generation request

# Integrates:
- AgentOrchestrator for pipeline execution
- Request/Response validation with Pydantic
```

#### `app/agents/*.py` - Individual Agents

```python
# Each agent has:
- __init__()           → Initialize with GeminiService
- main_method()        → Process input and generate output
  - planner.create_plan()
  - executor.execute_plan()
  - validator.validate()
  - refiner.refine()
```

#### `app/orchestrator/agent_flow.py` - Orchestrator

```python
# Responsibilities:
- Initialize all agents
- Execute pipeline in sequence
- Handle data flow between agents
- Log each step
- Error handling and recovery
- Calculate timing metrics
```

#### `app/services/gemini_service.py` - LLM Service

```python
# Responsibilities:
- Initialize Gemini API client
- Generate text with configurable parameters
- Handle API errors
- Support streaming responses
- Temperature and token configuration
```

#### `app/models/schemas.py` - Data Validation

```python
# Pydantic models:
- GenerateRequest         → Input validation
- GenerateResponse        → Output structure
- AgentStepResponse       → Agent step format
- HealthResponse          → Health check response
```

#### `app/utils/prompts.py` - Prompt Templates

```python
# Prompt templates:
- PLANNER_PROMPT          → Create structured plans
- EXECUTOR_PROMPT         → Generate code
- VALIDATOR_PROMPT        → Validate code
- REFINER_PROMPT          → Improve code

# Each template is customizable with variables
```

## Frontend Architecture

### Next.js Project Structure

```
frontend/
├── app/
│   ├── page.tsx           # Main page (dashboard)
│   ├── layout.tsx         # Root layout wrapper
│   ├── globals.css        # Global styles
│   ├── components/        # Reusable components
│   │   ├── PromptInput.tsx      # Input component with context
│   │   ├── AgentSteps.tsx       # Agent steps visualization
│   │   └── OutputPanel.tsx      # Final output display
│   └── lib/
│       └── api.ts         # API client (axios wrapper)
├── package.json           # Dependencies
├── tsconfig.json          # TypeScript configuration
├── tailwind.config.js     # Tailwind CSS configuration
├── next.config.js         # Next.js configuration
└── Dockerfile             # Docker setup
```

### Component Breakdown

#### `page.tsx` - Main Dashboard

```typescript
// Responsibilities:
- Manage state (steps, output, loading, error)
- Backend health check on mount
- Handle form submission
- Display layout
- Manage API calls
```

#### `PromptInput.tsx` - Input Component

```typescript
// Features:
- Text area for main prompt
- Optional context input
- Loading state handling
- Input validation
```

#### `AgentSteps.tsx` - Visualization

```typescript
// Features:
- Display all agent steps
- Color-coded by agent type
- Input/output preview
- Timestamps
- Loading animation
```

#### `OutputPanel.tsx` - Result Display

```typescript
// Features:
- Display final code output
- Copy to clipboard button
- Error display
- Loading state
- Empty state message
```

#### `api.ts` - API Client

```typescript
// Exports:
- generateCode()         → Call /api/generate
- healthCheck()          → Call /api/health
- TypeScript interfaces
- Axios client instance
```

## Data Flow

### Request Lifecycle

```
1. USER INTERACTION (Frontend)
   │
   ├─ Enter prompt in textarea
   ├─ Optional: Add context
   └─ Click "Generate Code"
                │
                ▼
2. FRONTEND PROCESSING
   │
   ├─ Validate input
   ├─ Set loading state
   ├─ Call generateCode() from api.ts
   └─ POST to http://localhost:8000/api/generate
                │
                ▼
3. BACKEND ROUTING (FastAPI)
   │
   ├─ POST /api/generate route handler
   ├─ Validate request with Pydantic
   └─ Call AgentOrchestrator.execute()
                │
                ▼
4. ORCHESTRATOR EXECUTION
   │
   ├─ Create request ID
   ├─ Call Planner Agent
   │   └─ Gemini API → Plan
   ├─ Call Executor Agent
   │   └─ Gemini API → Code
   ├─ Call Validator Agent
   │   └─ Gemini API → Feedback
   ├─ Call Refiner Agent (if issues)
   │   └─ Gemini API → Refined code
   └─ Collect all steps with timestamps
                │
                ▼
5. RESPONSE GENERATION
   │
   ├─ Build GenerateResponse object
   ├─ Include all steps
   ├─ Include final output
   └─ Return as JSON
                │
                ▼
6. FRONTEND DISPLAY
   │
   ├─ Update steps state
   ├─ Update output state
   ├─ Clear loading state
   ├─ Render AgentSteps component
   └─ Render OutputPanel component
```

## Configuration & Settings

### Backend Settings (`app/config/settings.py`)

```python
# Environment variables read via pydantic-settings
- GEMINI_API_KEY          # Required! From .env
- DEBUG                   # false for production
- LOG_LEVEL               # INFO, DEBUG, WARNING, ERROR
- HOST                    # 0.0.0.0 for all interfaces
- PORT                    # 8000 default
- CORS_ORIGINS            # Allowed frontend origins
- MODEL_NAME              # gemini-1.5-flash (can change)
- TEMPERATURE             # 0.7 default (0-2 range)
- MAX_TOKENS              # 4096 default
```

### Frontend Configuration

```javascript
// Environment variables
-NEXT_PUBLIC_API_URL; // Backend URL (http://localhost:8000)

// Note: NEXT_PUBLIC_ prefix makes it accessible to browser
```

## Development Practices

### Adding a New Feature

#### Backend Example: Add new agent type

```python
# 1. Create agent file (app/agents/new_agent.py)
from app.services.gemini_service import get_gemini_service

class NewAgent:
    def __init__(self):
        self.gemini = get_gemini_service()

    def process(self, input_text):
        prompt = PromptTemplates.get_new_prompt(input_text)
        return self.gemini.generate(prompt)

# 2. Update orchestrator (app/orchestrator/agent_flow.py)
from app.agents.new_agent import NewAgent

class AgentOrchestrator:
    def __init__(self):
        self.new_agent = NewAgent()

    def execute(self, request, context=None):
        # ... existing code ...
        output = self.new_agent.process(input_text)
        steps.append(AgentStepResponse(...))

# 3. Update prompt templates (app/utils/prompts.py)
class PromptTemplates:
    NEW_AGENT_PROMPT = """Your prompt here..."""

    @classmethod
    def get_new_prompt(cls, input_text):
        return cls.NEW_AGENT_PROMPT.format(input=input_text)
```

#### Frontend Example: Add new component

```typescript
// 1. Create component (app/components/NewComponent.tsx)
export default function NewComponent() {
  return <div>Component content</div>;
}

// 2. Use in page.tsx
import NewComponent from "./components/NewComponent";

export default function Home() {
  return (
    <div>
      <NewComponent />
    </div>
  );
}
```

### Testing Agents

```bash
# Test individual agent
cd backend
python -c "
from app.agents.planner import PlannerAgent
agent = PlannerAgent()
plan = agent.create_plan('Create a Python class')
print(plan)
"
```

### Customizing Prompts

Edit `backend/app/utils/prompts.py`:

```python
PLANNER_PROMPT = """
Your custom prompt template here...
Support {request} and {context} variables
"""
```

## Performance Optimization

### Current Design

- Temperature settings per agent (0.3-0.7)
- Token limits to control output size
- Modular agents for independent scaling

### Future Improvements

- Caching common requests
- Parallel agent execution (where applicable)
- Rate limiting by user/API key
- Output compression
- Streaming responses

## Error Handling Strategy

### Backend Error Handling

```python
# Each agent has try-catch
try:
    output = self.gemini.generate(prompt)
except Exception as e:
    logger.error(f"Error: {str(e)}")
    raise

# Orchestrator logs all steps
# API returns 500 with error detail
```

### Frontend Error Handling

```typescript
try {
  const response = await generateCode(prompt);
} catch (error) {
  const message = error.message;
  setError(message); // Display to user
}
```

## Logging Strategy

### Debug Logs

```python
logger.info("Action: Starting pipeline")
logger.debug("Variable: request_id = a1b2c3d4")
logger.error("Error: API call failed")
```

### Log Levels

- `DEBUG`: Detailed execution trace
- `INFO`: Important milestones
- `WARNING`: Potential issues
- `ERROR`: Failures that need attention

---

## Quick Reference

### Add New Endpoint

1. Add method in `routes.py`
2. Create Pydantic schema in `schemas.py`
3. Test with Swagger: http://localhost:8000/docs

### Change Model

Edit `config/settings.py`:

```python
MODEL_NAME = "gemini-2.0-pro"  # or different model
```

### Adjust Agent Temperature

Edit respective agent file:

```python
self.gemini.generate(prompt, temperature=0.5)  # Lower = more consistent
```

### Add CORS Origin

Edit `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com", ...],
    ...
)
```

---

This architecture is designed to be:

- **Modular**: Easy to add/modify agents
- **Scalable**: Each agent independent
- **Maintainable**: Clear separation of concerns
- **Testable**: Each component can be tested independently
- **Extensible**: Add features without breaking existing code

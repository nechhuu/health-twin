# Trauma Digital Twin

A web application for modeling trauma injuries, predicting tissue damage, and providing treatment recommendations based on patient data and impact parameters.

## Features

- **Comprehensive Patient Data**: 50 parameters across 5 categories
  - Anthropometric measurements (age, sex, height, weight, BMI, etc.)
  - Physiological baseline (vital signs, lab values)
  - Anatomical measurements (organ sizes, bone density, etc.)
  - Trauma impact parameters (force, velocity, collision angle, etc.)
  - Complication factors and medications

- **AI-Powered Analysis**:
  - LLM integration (Claude or OpenAI GPT) for medical reasoning
  - Physics-based impact calculations
  - Injury prediction with AIS severity scoring
  - ISS (Injury Severity Score) calculation
  - Survival probability estimation

- **Detailed Results**:
  - Predicted injuries by body region
  - Physiological dynamics over time
  - Complication risk assessment
  - Prioritized treatment recommendations

## Technology Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: HTML/CSS/JavaScript + Bootstrap 5
- **AI Engine**: Claude API (Anthropic) or OpenAI GPT
- **Scientific Computing**: NumPy

## Prerequisites

- Python 3.9+
- pip (Python package manager)
- API key for Claude (Anthropic) or OpenAI

## Installation

### 1. Clone or Download the Project

```bash
cd C:\Users\meden\WindsuftProjects\HealtModel
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
# Application Settings
DEBUG=True

# Database
DATABASE_URL=sqlite+aiosqlite:///./trauma_digital_twin.db

# AI/LLM Configuration
AI_PROVIDER=claude
ANTHROPIC_API_KEY=your_anthropic_api_key_here
# OR
# AI_PROVIDER=openai
# OPENAI_API_KEY=your_openai_api_key_here

CLAUDE_MODEL=claude-sonnet-4-5-20250929
OPENAI_MODEL=gpt-4
```

Replace `your_anthropic_api_key_here` with your actual API key from:
- Anthropic: https://console.anthropic.com/
- OpenAI: https://platform.openai.com/

## Running the Application

### Start the Server

```bash
python -m uvicorn app.main:app --reload
```

Or:

```bash
python app/main.py
```

The application will be available at:
- Web Interface: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

## Usage

### Web Interface

1. **Navigate to**: http://localhost:8000
2. **Click**: "New Patient Analysis"
3. **Enter Patient Data** across 5 tabs:
   - Tab 1: Anthropometric measurements
   - Tab 2: Physiological measurements
   - Tab 3: Anatomical measurements
   - Tab 4: Trauma impact parameters
   - Tab 5: Complications and medications
4. **Click**: "Run Trauma Analysis"
5. **View Results**: Comprehensive analysis with injuries, physiology, complications, and treatment recommendations

### API Usage

See interactive API documentation at http://localhost:8000/docs

Example workflow:

```python
import requests

BASE_URL = "http://localhost:8000/api/v1"

# 1. Create patient
patient = requests.post(f"{BASE_URL}/patients/", json={
    "external_id": "P12345"
}).json()

# 2. Submit anthropometric data
requests.post(f"{BASE_URL}/measurements/anthropometric/{patient['id']}", json={
    "age": 35,
    "sex": "male",
    "height": 175,
    "weight": 75,
    # ... other fields
})

# 3. Submit physiological data
requests.post(f"{BASE_URL}/measurements/physiological/{patient['id']}", json={
    "heart_rate": 80,
    "bp_systolic": 120,
    # ... other fields
})

# 4. Create trauma scenario
scenario = requests.post(f"{BASE_URL}/trauma/scenario", json={
    "patient_id": patient["id"],
    "scenario_type": "Vehicle Collision",
    "description": "High-speed frontal collision"
}).json()

# 5. Submit impact parameters
requests.post(f"{BASE_URL}/trauma/impact-parameters/{scenario['id']}", json={
    "force": 15000,
    "velocity": 13.89,  # 50 km/h
    # ... other fields
})

# 6. Run analysis
analysis = requests.post(f"{BASE_URL}/trauma/analyze", json={
    "trauma_scenario_id": scenario["id"]
}).json()

# 7. Get results
results = requests.get(f"{BASE_URL}/trauma/results/{analysis['analysis_id']}").json()
```

## Project Structure

```
trauma_digital_twin/
├── app/
│   ├── main.py                    # FastAPI application
│   ├── config.py                  # Settings
│   ├── api/v1/
│   │   ├── endpoints/             # API routes
│   │   │   ├── patients.py
│   │   │   ├── measurements.py
│   │   │   └── trauma.py
│   │   └── schemas/               # Pydantic models
│   │       ├── measurements.py
│   │       └── analysis.py
│   └── db/
│       ├── session.py             # Database connection
│       └── models/                # SQLAlchemy models
│
├── trauma_engine/
│   ├── engine.py                  # Main orchestrator
│   ├── llm/
│   │   ├── client.py              # LLM API client
│   │   ├── prompts.py             # Medical prompts
│   │   └── parser.py              # Response parser
│   └── physics/
│       └── impact_calculator.py   # Impact physics
│
├── frontend/
│   ├── index.html                 # Dashboard
│   ├── patient-form.html          # Data entry (5 tabs)
│   ├── analysis-results.html      # Results display
│   ├── css/main.css
│   └── js/
│       ├── api.js                 # API client
│       └── forms.js               # Form handling
│
├── requirements.txt
└── README.md
```

## Understanding the Results

### ISS (Injury Severity Score)

- **< 9**: Minor trauma
- **9-15**: Moderate trauma
- **16-24**: Serious trauma
- **≥ 25**: Severe/Critical trauma

### AIS (Abbreviated Injury Scale)

- **1**: Minor
- **2**: Moderate
- **3**: Serious
- **4**: Severe
- **5**: Critical
- **6**: Maximal (currently untreatable)

### Treatment Priorities

- **IMMEDIATE**: Life-threatening, requires instant intervention
- **URGENT**: Serious, requires intervention within minutes
- **PRIORITY**: Important, requires intervention within hours
- **ROUTINE**: Standard care, can be scheduled

## Limitations & Disclaimers

⚠️ **IMPORTANT**: This application is for **educational and research purposes only**.

- This is a **simulation tool**, not a medical device
- **NOT** for clinical decision-making or patient care
- Predictions are based on AI models and may not be accurate
- Always consult qualified medical professionals for real trauma cases
- No liability for decisions made based on this tool's output

## Troubleshooting

### Database Issues

If you encounter database errors, reinitialize the database:

```bash
rm trauma_digital_twin.db
python -c "import asyncio; from app.db.session import init_db; asyncio.run(init_db())"
```

### LLM API Errors

- Verify API key is correct in `.env`
- Check API quota/billing status
- Ensure internet connection
- Try switching providers (Claude ↔ OpenAI)

### Import Errors

Make sure virtual environment is activated and dependencies are installed:

```bash
pip install -r requirements.txt
```

## Development

### Running Tests

```bash
pytest
```

### Database Migrations

For production, consider using Alembic for database migrations:

```bash
pip install alembic
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### Production Deployment

For production:

1. Switch to PostgreSQL
2. Set `DEBUG=False`
3. Use proper secret key management
4. Configure CORS appropriately
5. Use production ASGI server (e.g., Gunicorn + Uvicorn workers)
6. Set up proper logging
7. Use HTTPS

## Contributing

This is an educational project. Contributions are welcome for:

- Improved physics calculations
- Better injury prediction models
- Enhanced visualizations
- Additional medical validation
- Documentation improvements

## License

This project is provided as-is for educational purposes.

## Acknowledgments

- AIS/ISS scoring based on established trauma medicine standards
- Physics calculations based on biomechanics literature
- AI-powered analysis using Claude (Anthropic) or GPT (OpenAI)

## Contact

For questions or feedback about this implementation, please open an issue in the project repository.

---

**Version**: 1.0.0
**Last Updated**: January 2026

# Contributing

## Local verification

### API

```bash
pip install -r services/orchestrator_api/requirements.txt
python -m pytest tests -q
```

### Dashboard

```bash
cd apps/dashboard
npm install
npm run build
```

## Pull request expectations

- explain what changed
- explain how it was verified
- keep roadmap claims aligned with the code that ships

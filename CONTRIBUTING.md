# Contributing

## Run the app

```sh
cd ContextPulse_AI/cp4
pip install -r requirements.txt
cp .env.example .env        # optional: add GEMINI_API_KEY
uvicorn app.main:app --reload
```

Without `GEMINI_API_KEY` the app uses built-in fallback reminders.

## Run the tests

```sh
cd ContextPulse_AI/cp4
python -m pytest -q
```

The test suite never calls the real Gemini API.

## Simulate IDE traffic

```sh
python simulator.py events --interval 5
python simulator.py answer MEETING_LOAD
python simulator.py reset
```

## Privacy rules

Events must contain metadata only. Do not add fields that carry source code, keystrokes or screen content; the API rejects them on purpose.

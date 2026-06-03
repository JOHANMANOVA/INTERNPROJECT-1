# AI SQL Query Generator

A simple Python CLI app that converts plain-English SQL requirements into SQL queries using the OpenAI API.

## Files

- `app.py` - Main CLI application.
- `.env` - Environment variables, including `OPENAI_API_KEY`.
- `requirements.txt` - Python dependencies.
- `README.md` - Project documentation.

## Setup

1. Create a virtual environment:

```bash
python -m venv venv
```

2. Activate it:

- Windows:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your `.env` file with your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the app:

```bash
python app.py
```

Then enter a description like:

```
Create Employee table with emp_id primary key, name, salary, department, joining date
```

The app will print the generated SQL query.

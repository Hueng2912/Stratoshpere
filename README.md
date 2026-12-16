# Clothing AI output checks

## Install and run on Windows PowerShell

Python must be installed before PowerShell can run `python`. Install Python from
[python.org](https://www.python.org/downloads/windows/) or the Microsoft Store,
then close and reopen PowerShell. In the project folder, confirm it is available:

```powershell
python --version
```

Set up the project environment once. The `.venv` folder keeps pytest installed
for this project; keep that folder between runs:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Whenever you open a new PowerShell window, go to the project folder and activate
the existing environment before running the requested command:

```powershell
cd D:\AWS\Clothing_testing_ai
.\.venv\Scripts\Activate.ps1
python -m pytest -v -s
```

If PowerShell blocks activation, run pytest directly through the environment's
Python instead (this also keeps the install project-local):

```powershell
.\.venv\Scripts\python.exe -m pytest -v -s
```

The suite reads 100 Vietnamese clothing-product questions from `test_cases.json`.
Each case has a Vietnamese customer question, expected phrases, and forbidden phrases.
Twenty-five cases are marked advanced and include negation, multiple conditions,
aliases, comparisons, and ambiguous wording.

Paste the AI's response into that case's `ai_output` field before running pytest.
Cases with a blank `ai_output` are skipped. Pytest checks pasted responses for the
case's expected and forbidden phrases; it does not call the AI or start its model server.

## Run on Linux or WSL

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v -s
```

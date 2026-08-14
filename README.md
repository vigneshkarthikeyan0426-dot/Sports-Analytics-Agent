# Sports Analytics Agent

This is a very simple beginner-friendly Python project that behaves like a tiny AI agent.

The project reads badminton player data from a CSV file and responds to basic questions in the terminal.

## What this project does

- Reads data from `players.csv`
- Asks the user a question in the terminal
- If the user asks for `top players`, it displays the CSV data
- If the user asks for `top ranked player`, it displays the player with rank 1
- If the question is not supported, it gives a friendly message

This is a simple example of an "agent" because it:

1. Receives a user request
2. Reads data
3. Makes a decision
4. Returns a result

That is the basic idea behind many AI agents.

## Project structure

```text
Sports-Analytics-Agent/
├── players.csv
├── agent.py
├── README.md
├── requirements.txt
└── .gitignore
```

## File explanations

### 1. `players.csv`
This file stores the player data.

Example rows:
- rank
- name
- country
- points
- category

It is a CSV file, which means it stores data in rows and columns, similar to a spreadsheet.

### 2. `agent.py`
This file contains the logic for the agent.

It:
- opens the CSV file
- reads the data
- asks the user a question
- checks the question
- prints the answer

### 3. `README.md`
This file explains the project and how to run it.

### 4. `requirements.txt`
This file lists Python packages needed for the project.

For this beginner project, we only need Python standard library modules and no extra package installs.

### 5. `.gitignore`
This file tells Git which files and folders to ignore when pushing code to GitHub.

Examples include:
- `__pycache__/`
- `.venv/`
- files created by Python

## How to run the project

### 1. Create a virtual environment

Open a terminal in the project folder and run:

```bash
python -m venv .venv
```

Then activate it:

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

### 2. Install requirements

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python agent.py
```

You will see something like:

```text
What would you like to know? (for example: 'top players' or 'top ranked player'):
```

Then type:

```text
top players
```

or

```text
top ranked player
```

## Example output

If you type:

```text
top players
```

The program will print all players from the CSV.

If you type:

```text
top ranked player
```

The program will print only the player with rank 1.

## GitHub commands

To push this project to GitHub, use these commands:

```bash
git add .
git commit -m "Initial Sports Analytics Agent"
git push
```

## Beginner learning notes

### What is Git?
Git is a tool that tracks changes in your project files.

### What is GitHub?
GitHub is a website where you can upload your Git projects and share them with others.

### Why do we use a virtual environment?
A virtual environment keeps project dependencies separate from other Python projects on your computer.

### Why do we use `.gitignore`?
It prevents unnecessary files from being uploaded to GitHub.

### Why is this a simple AI agent?
Because it takes an input, reads data, makes a rule-based decision, and gives a response.

This is a very simple form of Agentic AI, and it is a great beginner project.

## Summary

This project teaches:
- Python basics
- CSV file handling
- terminal input
- simple decision-making
- beginner Agentic AI concepts
- Git and GitHub workflow

Have fun learning!

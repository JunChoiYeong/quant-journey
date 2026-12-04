---
title: Start here - coding from zero
---

# Start here: Python, Git and AI-assisted coding from zero

[Phase 0](README.md)

## 1. The six things and how they fit

| Thing | What it is | Everyday analogy |
|---|---|---|
| **Python** | A language for giving the computer instructions | A very obedient calculator that reads recipes |
| **A `.py` file (script)** | A text file of Python instructions, run top to bottom | A written recipe |
| **Terminal** | A window where you type commands instead of clicking | Texting your computer |
| **VS Code** | The program where you write, run and save code | Microsoft Word, but for code |
| **Git** | Tracks every saved version of your files | "Save game" slots with a history you can go back to |
| **GitHub** | Website that stores your git project online (and hosts your study site) | Google Drive for git projects |

The daily loop: **open VS Code → write a little code → run it → read the output or error → fix → save a snapshot with git → upload to GitHub.**

## 2. Python: the 10 ideas you actually need

```python
# 1. A comment starts with #. Python ignores it. Write notes to yourself.

# 2. Variables: a name that holds a value
price_start = 100
price_end = 110

# 3. Arithmetic
ret = price_end / price_start - 1      # 0.1 means +10%

# 4. Printing: how you see results
print(ret)

# 5. Types: numbers, text, True/False, lists, dictionaries
ticker = "AAPL"                         # text (string)
prices = [100, 102, 99, 105]            # list: ordered values
weights = {"JOBY": 0.26, "CRCL": 0.24}  # dict: name -> value

# 6. Functions: a reusable mini-recipe
def simple_return(p0, p1):
    return p1 / p0 - 1

print(simple_return(100, 110))

# 7. if / else: decisions
if ret > 0:
    print("gain")
else:
    print("loss")

# 8. Loops: repeat for each item
for p in prices:
    print(p)

# 9. Libraries: other people's code you import
import numpy as np      # fast maths on lists of numbers
import pandas as pd     # tables with dates, like Excel inside Python

# 10. pandas does the finance work
px = pd.Series(prices)
print(px.pct_change())  # daily returns in one line
```

**Indentation matters.** The spaces at the start of a line show what belongs inside a function, `if` or loop. Use 4 spaces (VS Code does it for you).

### Three ways to run Python
1. **Run a file:** `python phase0/week1_python.py` in the terminal. Runs the whole recipe.
2. **Run one cell:** our files have `# %%` lines. In VS Code, click **Run Cell** above them. Best for learning: run a bit, look, run the next bit.
3. **Interactive:** type `python` in the terminal, then type lines one by one. Type `exit()` to leave. Good for quick tests.

### Errors are normal: how to read them
When something breaks, Python prints a **traceback**. **Read it from the bottom up.** The last line says what went wrong; the lines above say where.

| Last line says | Usually means | Fix |
|---|---|---|
| `NameError: name 'px' is not defined` | You used a name before creating it, or misspelled it | Check spelling and order of cells |
| `IndentationError` | Spaces at the start of a line are wrong | Line up the block with 4 spaces |
| `ModuleNotFoundError: No module named 'pandas'` | Your virtual environment is not active | Run `.venv\Scripts\activate` |
| `TypeError` | Mixing incompatible things (e.g. text + number) | Print the values and their `type()` |
| `NotImplementedError: TODO` | In our exercises: you have not written that function yet | That's your task |

## 3. The terminal: the only commands you need at first

| Command | Does |
|---|---|
| `cd quant-journey` | Go into a folder |
| `cd ..` | Go up one folder |
| `dir` (Windows) / `ls` | List files here |
| `python file.py` | Run a Python file |
| `.venv\Scripts\activate` | Turn on this project's private Python (you'll see `(.venv)` at the start of the line) |
| `pip install pandas` | Download a library into the active environment |

**Virtual environment (`.venv`)**: a private box of libraries for this project, so projects don't break each other. Activate it every time you open a new terminal.

**Windows gotcha:** if activation says *"running scripts is disabled on this system"*, run once:
`Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`, then try again.

## 4. Git: save points for your work

| Word | Meaning |
|---|---|
| **Repository (repo)** | A project folder that git watches. `quant-journey` is one. |
| **Commit** | A saved snapshot with a message, like "week1: returns done". You can always go back to it. |
| **Stage (`add`)** | Choosing which changed files go into the next snapshot |
| **Push** | Upload your commits to GitHub |
| **Pull** | Download changes from GitHub |
| **Branch** | A parallel copy to try something without touching the main version |
| **Pull request (PR)** | On GitHub: "here are my branch's changes, please review and merge into main" |

### Your daily git routine (4 commands)
```bash
git status                         # what changed?
git add .                          # stage everything that changed
git commit -m "W1D3: log returns"  # snapshot with a clear message
git push                           # upload to GitHub
```

**Prefer buttons?** VS Code's **Source Control** panel (the branch icon on the left) does the same: type a message, click **Commit**, then **Sync Changes**.

**Good habits:** commit at the end of every study session; one idea per commit; messages say *what* you did; never commit passwords or big data files (`.gitignore` already blocks them).

## 5. Vibe coding: using AI without fooling yourself

"Vibe coding" means describing what you want in plain words and letting an AI write the code, often without reading it closely. It is great for building quick tools. **For learning, and for money decisions, it is dangerous**: in quant work, the worst bugs don't crash. They run and give a believable wrong number (using future data by accident, annualizing wrongly, mixing up dates).

### Two modes: pick one consciously

| | Learning mode (Phase 0-2) | Building mode (later) |
|---|---|---|
| Who writes the first draft | You | AI may draft |
| What you ask AI for | Hints, explanations, error meanings | Code, tests, refactors |
| Rule | Never paste code you can't explain line by line | Every result must pass a check you understand |

### The learning-mode routine
1. **Try first for 15-20 minutes.** Write something, even if it's wrong.
2. **Ask for a hint, not the answer.** Paste your attempt plus the error.
3. **Make the AI teach.** Ask it to explain each line, then close the chat and rewrite it yourself.
4. **Verify.** Run the self-checks. Change an input and predict the output before running.
5. **Write one sentence in your journal** about what you learned.

### Prompts that work

- *"I'm a beginner learning pandas. Here's my code and the error. Don't fix it for me: explain what the error means and give me one hint."*
- *"Explain this line by line as if I've never coded: `px.resample('ME').last().pct_change()`"*
- *"I think annualized volatility is std × 252. Am I right? If not, explain why with a tiny example."*
- *"Give me 3 practice exercises like this one, with self-checks, no solutions."*
- *"Review my function for bugs a quant would care about: look-ahead bias, off-by-one dates, wrong scaling."*

### Tools
- **Chat AI** (Claude, ChatGPT, or your quant manager in Aside): explanations and hints.
- **GitHub Copilot** in VS Code: autocomplete suggestions as you type. **Turn its autocomplete off during Phase 0 exercises** (Settings → search "inline suggest"), otherwise it will solve the exercises before you think.

## 6. A complete 2-hour study session

1. **(5 min)** Open VS Code → open `quant-journey` folder → open terminal → `.venv\Scripts\activate` → `git pull`.
2. **(60 min) Study:** read the day's chapter. Type every example yourself in a scratch file; don't copy-paste.
3. **(45 min) Do:** open the exercise file, fill in one function, run, read PASS/FAIL, repeat.
4. **(10 min) Wrap up:** add a line to `journal/phase0-log.md` → `git add .` → `git commit -m "W1D3: ..."` → `git push`.

## 7. If you're stuck

1. Read the error's last line.
2. `print()` the variables right before the failing line.
3. Search the exact error message.
4. Ask an AI for a hint (with your code + error).
5. Still stuck after 30 minutes? Write down what you tried and ask your quant manager.

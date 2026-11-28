# First API Call

My Week 3 assignment for AI Mentor FCI. It's one Python script that sends a question to the Gemini API, prints the answer, and shows how many tokens the call used and what it would cost.

## How to run it

Install the libraries:

```
pip install openai python-dotenv
```

Make a `.env` file in the same folder and put your key in it:

```
GEMINI_API_KEY=your-key-here
```

Then run:

```
python first_api_call.py
```

## What I tried

I asked the same question (the difference between binary and decimal) with two models:

| Model | Input | Output | Total | Cost |
|---|---|---|---|---|
| gemini-3.1-flash-lite | 46 | 138 | 184 | $0.000218 |
| gemini-3.5-flash-lite | 46 | 147 | 193 | $0.000381 |

The input is the same in both because the prompt didn't change. The 3.5 model cost more because it charges more per token, and its answer was a bit longer too.

The full outputs are in the two `.txt` files.

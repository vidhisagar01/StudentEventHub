# prompt_log.md — Student Event Hub
**Student Name:** ___________________  **Roll No:** ___________  **Date:** ___________

> Fill every entry as you work. Minimum: **4 prompts in Part A** + **3 prompts in Part B**.
> Must cover at least **3 of 6 categories** across the full log.
> Every entry must follow the exact format below.

---

## PART A — Prompts

---

## Prompt #1 — [HH:MM] — WDT-I
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [DESIGN]
**My Prompt (verbatim):**
```
I am building a single-page college event website called "Student Event Hub".
It needs a sticky header with a nav bar, a featured events section, a browse-by-category section,
and a contact section. What semantic HTML5 elements should I use for each section?
Should I use <div> or are there better choices?
```
**AI Response Summary:**
[Describe in 2–3 lines what the AI suggested — e.g., it recommended <header>, <nav>, <main>, <section>, <article>, <footer> and explained why <div> should be avoided for structural containers.]

**My Decision:**
[What you accepted / changed / rejected — e.g., "I followed the structure exactly but changed the nav links to use anchor IDs matching the section IDs."]

---

## Prompt #2 — [HH:MM] — WDT-I
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [CODE]
**My Prompt (verbatim):**
```
Write the CSS for a horizontal navigation bar using Flexbox. The nav links should have a smooth
underline slide-in animation on hover using ::after pseudo-element. Use CSS custom properties
(variables) defined under :root for the colours. The primary colour is #e8b86d and background
is #0f0f1a.
```
**AI Response Summary:**
[2–3 lines: describe what CSS the AI generated.]

**My Decision:**
[What you kept / changed — e.g., "Kept the Flexbox layout and ::after trick, changed the transition duration to 0.25s for snappier feel."]

---

## Prompt #3 — [HH:MM] — PYP
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [CODE]
**My Prompt (verbatim):**
```
Write a Python function called load_events(filepath) that reads a CSV file using csv.DictReader
and returns a list of dictionaries. It should also convert the 'Seats' column to integer.
If the file does not exist, it should print a warning and return an empty list.
```
**AI Response Summary:**
[2–3 lines: describe what the AI generated.]

**My Decision:**
[What you kept / changed.]

---

## Prompt #4 — [HH:MM] — PYP
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [DEBUG]
**My Prompt (verbatim):**
```
[Paste the actual error message from pytest here, e.g.:]
My pytest test test_get_upcoming_events_sorted is failing with this error:
    AssertionError: Expected first event to be 'Freshers Welcome Party' (2025-08-10),
    got 'Tech Fest 2025'.
Here is my get_upcoming_events function:
[paste your function code here]
What is wrong and how do I fix it?
```
**AI Response Summary:**
[2–3 lines: what the AI identified as the bug and what fix it suggested.]

**My Decision:**
[What you changed — e.g., "AI pointed out I was sorting as strings not datetime objects. I imported datetime and used strptime."]

---

## PART B — Prompts

---

## Prompt #5 — [HH:MM] — AO-AI
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [CODE]
**My Prompt (verbatim):**
```
[Paste the SUMIF prompt you used for the Excel task here.]
```
**AI Response Summary:**
[2–3 lines.]

**My Decision:**
[What you kept / changed.]

---

## Prompt #6 — [HH:MM] — AO-AI
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [CODE]
**My Prompt (verbatim):**
```
[Paste the image generation prompt you used for the event poster here — from poster_brief.txt.]
```
**AI Response Summary:**
[2–3 lines: describe what the AI generated for the poster.]

**My Decision:**
[What you kept / changed about the poster.]

---

## Prompt #7 — [HH:MM] — AO-AI
**Tool:** Claude.ai / ChatGPT / Gemini / Copilot
**Category:** [VALIDATE]
**My Prompt (verbatim):**
```
[Paste any validation or review prompt — e.g., asking AI to review your circular for errors.]
```
**AI Response Summary:**
[2–3 lines.]

**My Decision:**
[What you accepted / rejected.]

---

## Prompt Summary Table

| # | Time | Course | Category | Tool | One-line summary |
|---|------|--------|----------|------|-----------------|
| 1 | | WDT-I | DESIGN | | |
| 2 | | WDT-I | CODE | | |
| 3 | | PYP | CODE | | |
| 4 | | PYP | DEBUG | | |
| 5 | | AO-AI | CODE | | |
| 6 | | AO-AI | CODE | | |
| 7 | | AO-AI | VALIDATE | | |

**Categories used (mark ✓):**
- [ ] DESIGN
- [ ] CODE
- [ ] TEST
- [ ] VALIDATE
- [ ] DEBUG
- [ ] REFACTOR

**Total prompts logged:** ___  **Categories covered:** ___ / 6

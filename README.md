# Canvas Autograder

**This is a very custom tool.** It was built to grade Canvas discussion posts by word count: every post with at least a minimum number of words gets a set score. It saves a TA from opening each one to check its length, but it may need changes to suit other kinds of grading.

The word count is not the same algorithm Canvas uses, but it is pretty close. Check any post near the minimum by hand.

It only counts words. It does not judge quality or relevance.

> **New here, or not a programmer?** Follow the [step-by-step walkthrough](WALKTHROUGH.md). It covers everything from installing Python to posting grades. The rest of this page is a shorter reference.

## How to run it

A run previews what it would do and posts nothing. Grades are posted only when you add `--live`.

```
python autograder.py "<canvas-url>"
python autograder.py "<canvas-url>" --min-words 150 --points 2
python autograder.py "<canvas-url>" --live
```

The link can be an assignment page or a graded discussion. Paste it from the browser. The script prints the assignment name when it starts. Check that it is the one you meant, then read the preview before running again with `--live`.

| Option | Meaning |
|--------|---------|
| `url` | Canvas link to the assignment or graded discussion |
| `--min-words` | Fewest words that earn the score (default: 100) |
| `--points` | Points posted for a passing submission (default: 1) |
| `--live` | Post grades to Canvas. Without this flag, nothing is posted. |

`CANVAS_DOMAIN` near the top of `autograder.py` is the Canvas address. Change it only if this is used at a different school.

## How it works

1. Fetches every submission for one assignment.
2. Counts the words in each text submission.
3. Posts the score for each one that meets the minimum.

## First-time setup

You need Python 3 and a Canvas account that is allowed to grade in the course.

1. **Install dependencies:**

   ```
   pip install -r requirements.txt
   ```

2. **Create your own Canvas API token.** In Canvas, go to **Account > Settings** and choose **+ New Access Token**.

3. **Save the token** in a file named `.env` in the project folder:

   ```
   CANVAS_TOKEN=your_canvas_api_token_here
   ```

   The token gives access to your Canvas account. Don't share it or commit it (`.env` is already gitignored). If you were handed this project with a `.env` file in it, delete that file and create your own.

## What to expect

- **Already graded submissions are skipped**, so it is safe to run again, for example after late work comes in. It will not change an existing grade.
- **Submissions under the minimum are left ungraded**, not given a zero. Review those by hand.
- **Only text typed into Canvas is counted.** File uploads and links count as 0 words, as do students who have not submitted.
- **Due dates are ignored.** Late submissions are graded like any other.
- **A failed grade post is retried** when it is a network problem such as a timeout (3 attempts). If it still fails, the script moves on to the next student. Running it again will pick up anyone still ungraded.
- **Fetching is not retried.** If it fails or times out, run the script again.
- **A dry run says "Would grade"** and does not add those students to the Canvas total. Nothing is posted.

The run ends with a summary of the counts and the time taken.

## Word counting

- HTML tags are removed (Canvas submissions are HTML)
- HTML entities (`&amp;`, `&nbsp;`, etc.) are decoded
- URLs are removed so they don't inflate the count
- Only tokens with at least one letter, number or underscore count
- Hyphenated words such as "well-known" count as one word
- Text written without spaces between words, such as Chinese, is undercounted

## Project layout

| File | Contents |
|------|----------|
| `WALKTHROUGH.md` | Step-by-step setup and grading guide for non-programmers |
| `autograder.py` | The whole script |
| `test_autograder.py` | Tests for word counting, link parsing, and grading requests |
| `requirements.txt` | Python packages to install |
| `tickets/` | Planned improvements; start with `tickets/README.md` |

## Tests

```
pip install -r requirements.txt
python -m pytest test_autograder.py -v
```

The tests cover word counting, Canvas link parsing, looking up a graded discussion, and grading requests. They do not contact Canvas. Fetching submissions and retrying a failed grade post are not tested.

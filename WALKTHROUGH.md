# Step-by-step walkthrough

You don't need any programming experience. If you can click, copy, paste and download a file, you can do this.

**What this program does:** it looks at a Canvas discussion or assignment, counts the words each student wrote, and gives a set score to everyone who wrote enough.

**You can't post grades by accident.** The program only shows you a preview unless you add the word `--live` to the end of the command.

- **Part 1** is setup. You do it once per computer.
- **Part 2** is grading. You do it each time.

You need a Windows or Mac computer, and a Canvas account that can grade in the course.

---

## Part 1: Setup (once)

### Step 1. Install Python

Python is the free program that runs the autograder.

1. Go to <https://www.python.org/downloads/> and click the download button.
2. Open the file you downloaded.
3. **Windows:** if you see a checkbox that says **Add python.exe to PATH**, tick it before you continue. This is easy to miss, and it matters.
4. Follow the installer until it finishes.

### Step 2. Download the autograder

If someone sent you the project as a ZIP file, use that and skip to number 3.

1. Go to <https://github.com/ohmygodjustload/autograder>.
2. Click the green **Code** button, then **Download ZIP**.
3. Unzip it. **Windows:** right-click the ZIP file and choose **Extract All**. **Mac:** double-click it.
4. Move the unzipped folder somewhere easy to find, such as your Documents.
5. Open the folder until you can see a file called `autograder.py` (it may show as just `autograder`). You may have to open a second folder inside the first.

This is the **autograder folder**. You will come back to it each time.

### Step 3. Open a command window in that folder

This is a window where you paste a command and press Enter.

**Windows**

1. Open the autograder folder, so you can see the files inside it.
2. Click the address bar at the top of the window, type `powershell`, and press Enter.

**Mac**

1. Open the **Terminal** app (press Command and Space, type `Terminal`, press Return).
2. Type `cd` and then a space. Don't press Return yet.
3. Drag the autograder folder from Finder into the Terminal window, then press Return.

> **On a Mac, type `python3` wherever this guide says `python`.**

To check that everything is ready, copy this, paste it into the window, and press Enter:

```
python --version
```

You should see `Python 3` followed by more numbers. If not, see [Fixing problems](#fixing-problems).

**Pasting tip:** use Ctrl+V on Windows or Command+V on a Mac. If that doesn't work on Windows, right-click inside the window.

### Step 4. Install the extra pieces

Paste this and press Enter:

```
python -m pip install -r requirements.txt
```

A lot of text will scroll by. Wait until it stops and you can type again. A "notice" about a new version of pip is fine to ignore.

### Step 5. Get your Canvas token

A token is like a password that lets this program use Canvas as you.

1. Log in to Canvas in your web browser.
2. Click **Account** on the left, then **Settings**.
3. Scroll down to **Approved Integrations** and click **+ New Access Token**.
4. For the purpose, type `autograder`. Pick an expiration date, such as the end of the semester.
5. Click **Generate Token**.
6. Copy the long token it shows you. **Canvas shows it only once**, so keep that page open until you finish Step 6.

**Keep it private.** Anyone with your token can use Canvas as you. Don't email it, share it, or use someone else's.

If there is no **+ New Access Token** button, your school may have turned it off. Ask your Canvas help desk.

### Step 6. Save your token

1. Go back to the command window. Paste this whole line and press Enter:

   ```
   python -c "open('.env','w').write('CANVAS_TOKEN='+input('Paste your token here, then press Enter: ').strip())"
   ```

2. When it asks, paste your token and press Enter.

It may print a number or nothing at all. Both are fine. Your token is now saved in a file called `.env` in the autograder folder. Your computer may hide that file, so don't worry if you can't see it.

**Setup is done.** You won't need to repeat it on this computer unless your token expires.

---

## Part 2: Grading (each time)

### Step 1. Copy the Canvas link

1. In your web browser, open the graded discussion or assignment in Canvas.
2. Click the address bar at the top and copy the whole address.

It should look like one of these, with different numbers:

```
https://uwlac.instructure.com/courses/12345/discussion_topics/67890
https://uwlac.instructure.com/courses/12345/assignments/67890
```

Use the page for the discussion or assignment itself, not SpeedGrader or the Gradebook.

### Step 2. Open the command window

Do this the same way as in [Part 1, Step 3](#step-3-open-a-command-window-in-that-folder).

### Step 3. Run a preview

Type or paste this, with your own link between the quotation marks, and press Enter:

```
python autograder.py "PASTE-YOUR-LINK-HERE"
```

For example:

```
python autograder.py "https://uwlac.instructure.com/courses/12345/discussion_topics/67890"
```

This gives **1 point** to everyone with **at least 100 words**. To use different numbers, add them to the end:

```
python autograder.py "PASTE-YOUR-LINK-HERE" --min-words 150 --points 2
```

It takes at least half a second per student, so a big class can take a few minutes. Let it finish.

### Step 4. Check the preview

Nothing has been posted yet. Look for these things:

1. Near the top, `Mode: dry run`. This means it is only a preview.
2. The assignment name. Is it the right one?
3. The line for each student:

| What it says | What it means |
|--------------|---------------|
| `Would grade ...` | Wrote enough. Will get the points. |
| `Below word count threshold, skipping ...` | Didn't write enough, or didn't submit. Will be left blank, not given a zero. |
| `Skipping ... (already graded ...)` | Already has a grade. It won't be changed. |

Open a few of the posts in Canvas and see if the word counts look right. The count is close to Canvas's own, but not identical, so check anyone near the minimum yourself.

### Step 5. Post the grades

**This step puts real grades in Canvas, and the program has no undo.** To change a grade afterward, edit it in the Canvas Gradebook. Depending on your course settings, students may see their grades right away.

1. Press the **up arrow** key. Your last command comes back.
2. Add a space and `--live` to the end:

   ```
   python autograder.py "PASTE-YOUR-LINK-HERE" --live
   ```

   If you used `--min-words` or `--points` in the preview, keep them in.
3. Press Enter and wait for the **Grading Summary**.

### Step 6. Finish by hand

1. Open the Canvas Gradebook and check that the grades are there.
2. Look at the students who were left blank, and grade them yourself.

The program only counts words. It can't tell whether a post is on topic or any good.

If more students submit later, run it again. Anyone who already has a grade is skipped.

---

## Fixing problems

| What you see | What to do |
|--------------|------------|
| `python` is "not recognized" or "not found", or the Microsoft Store opens | On a Mac, use `python3`. On Windows, install Python again and tick **Add python.exe to PATH**. Then close the command window and open a new one. |
| `can't open file ... autograder.py` or `Could not open requirements file` | The command window is in the wrong folder. Close it and repeat [Part 1, Step 3](#step-3-open-a-command-window-in-that-folder). |
| `No module named ...` | Repeat Part 1, Step 4. |
| `CANVAS_TOKEN is not set` | Repeat Part 1, Step 6. |
| An error with `401` | Canvas didn't accept your token. It may have expired or been copied incompletely. Repeat Part 1, Steps 5 and 6. |
| An error with `403` or `404` | Check the link, and check that your Canvas account can grade in that course. |
| `Link must look like ...` or `Link must be an https URL ...` | Copy the link again from the discussion or assignment page itself. |
| `the following arguments are required: url` | The link is missing. Put it between the quotation marks. |
| `This discussion is not graded` | The discussion isn't set up for points in Canvas, so there is nowhere to put a grade. |
| A long block of text that mentions `timed out` or `ConnectionError` | Check your internet connection and run the same command again. |
| `Failed to grade ...` for one student | Run the same command again. It only tries students who don't have a grade yet. |

**To stop the program partway,** click the command window and press Ctrl+C (also Ctrl on a Mac). Grades already posted will stay.

**Asking for help?** Send a copy of the error message, but never your token or the `.env` file. The messages can include student names, so be careful who you send them to.

## When you're done being the TA

1. In Canvas, go to **Account > Settings**, find `autograder` under **Approved Integrations**, and delete it. The token stops working.
2. If you pass the folder on, delete the `.env` file first. If you can't see it, send the next person the download link from Part 1, Step 2 instead of your copy.

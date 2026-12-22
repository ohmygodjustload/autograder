"""Grade Canvas discussion posts by word count.

A run previews what it would do. Grades are posted only with --live.
"""

import argparse
import html
import os
import re
import time
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

load_dotenv()

CANVAS_DOMAIN = "https://uwlac.instructure.com"
base_url = f"{CANVAS_DOMAIN}/api/v1"

# Set once the Canvas token is loaded, before any API call.
headers = {}

# /courses/<id>/assignments/<id> or /courses/<id>/discussion_topics/<id>
CANVAS_URL_RE = re.compile(
    r"^/courses/(\d+)/(assignments|discussion_topics)/(\d+)/?$"
)


def non_negative_int(value):
    """argparse type that accepts 0 or a positive whole number."""
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"must be a whole number, got {value!r}")
    if number < 0:
        raise argparse.ArgumentTypeError("must be 0 or greater")
    return number


def non_negative_float(value):
    """argparse type that accepts 0 or a positive number."""
    try:
        number = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"must be a number, got {value!r}")
    if number < 0:
        raise argparse.ArgumentTypeError("must be 0 or greater")
    if number == int(number):
        return int(number)
    return number


def parse_args(argv=None):
    """Read the Canvas URL and options. The URL is required."""
    parser = argparse.ArgumentParser(
        description=(
            "Grade Canvas discussion posts by word count. "
            "Previews by default and posts grades only with --live."
        )
    )
    parser.add_argument(
        "url",
        help="Canvas link to an assignment or a graded discussion",
    )
    parser.add_argument(
        "--min-words",
        type=non_negative_int,
        default=100,
        help="fewest words that earn the score (default: 100)",
    )
    parser.add_argument(
        "--points",
        type=non_negative_float,
        default=1,
        help="points posted for a passing submission (default: 1)",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="post grades to Canvas (without this flag, nothing is posted)",
    )
    return parser.parse_args(argv)


def load_canvas_token():
    """Return CANVAS_TOKEN, or exit with a clear message if it is missing."""
    token = os.environ.get("CANVAS_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "CANVAS_TOKEN is not set. Create a .env file in the project folder "
            "containing CANVAS_TOKEN=your_canvas_api_token"
        )
    return token


def parse_canvas_url(url):
    """Return (course_id, kind, item_id) from an assignment or discussion link.

    kind is "assignments" or "discussion_topics". Trailing slashes and query
    strings are ignored. Raises ValueError for a malformed link or a link to a
    site other than CANVAS_DOMAIN.
    """
    raw = (url or "").strip()
    parsed = urlparse(raw)
    expected = urlparse(CANVAS_DOMAIN)
    if parsed.scheme != "https" or parsed.netloc.lower() != expected.netloc.lower():
        raise ValueError(
            f"Link must be an https URL on {CANVAS_DOMAIN}. Got: {url}"
        )

    match = CANVAS_URL_RE.fullmatch(parsed.path)
    if not match:
        raise ValueError(
            "Link must look like "
            f"{CANVAS_DOMAIN}/courses/<course_id>/assignments/<assignment_id> or "
            f"{CANVAS_DOMAIN}/courses/<course_id>/discussion_topics/<discussion_id>. "
            f"Got: {url}"
        )

    course_id, kind, item_id = match.groups()
    return int(course_id), kind, int(item_id)


def resolve_assignment_id(course_id, kind, item_id):
    """Return the assignment ID for an assignment link or a graded discussion.

    Returns None and prints a message if the discussion cannot be loaded or is
    not graded.
    """
    if kind == "assignments":
        return item_id

    url = f"{base_url}/courses/{course_id}/discussion_topics/{item_id}"
    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code != 200:
        print(
            f"Error fetching discussion: {response.status_code} - {response.text}"
        )
        return None

    assignment_id = response.json().get("assignment_id")
    if not assignment_id:
        print(
            "This discussion is not graded, so there is no assignment to post "
            "grades to. Open a graded discussion and copy its link."
        )
        return None
    return assignment_id


def get_assignment_name(course_id, assignment_id):
    """Return the assignment name from Canvas, or a placeholder if the lookup fails."""
    url = f"{base_url}/courses/{course_id}/assignments/{assignment_id}"
    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code == 200:
        return response.json().get("name", "Unknown Assignment")
    print(f"Error fetching assignment name: {response.status_code} - {response.text}")
    return "Unknown Assignment"


def get_submissions(course_id, assignment_id):
    """Return every submission for the assignment, including each student's name.

    Follows Canvas pagination. Returns None if any page fails.
    """
    url = f"{base_url}/courses/{course_id}/assignments/{assignment_id}/submissions"
    params = {"per_page": 100, "include": ["user"]}
    all_submissions = []

    while url:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        params = None
        if response.status_code != 200:
            print(f"Error fetching submissions: {response.status_code} - {response.text}")
            return None

        submissions = response.json()
        if not submissions:
            break

        all_submissions.extend(submissions)
        print(f"Fetched {len(submissions)} submissions (total so far: {len(all_submissions)})")

        url = response.links.get("next", {}).get("url")

    return all_submissions


def count_words(text):
    """Count words in a Canvas submission body after removing HTML and URLs."""
    if not text:
        return 0
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'https?://\S+', '', text)
    words = text.split()
    words = [w for w in words if re.search(r'\w', w)]
    return len(words)


def grade_submission(submission, course_id, assignment_id, points, live):
    """Post points for one submission. Without live, nothing is sent to Canvas.

    Live posts are retried up to 3 times when the request fails. Returns True
    on success.
    """
    if not live:
        return True

    url = (
        f"{base_url}/courses/{course_id}/assignments/{assignment_id}"
        f"/submissions/{submission['user_id']}"
    )
    grade_data = {"submission": {"posted_grade": str(points)}}

    for attempt in range(1, 4):  # 3 attempts
        try:
            response = requests.put(url, headers=headers, json=grade_data, timeout=30)
            if response.status_code in (200, 201):
                return True
            print(
                f"Error grading user {submission['user_id']}: "
                f"{response.status_code} - {response.text}"
            )
            return False
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt}/3 failed for user {submission['user_id']}: {e}")
            if attempt < 3:
                time.sleep(2)

    return False


def main():
    """Grade one assignment from a Canvas link, previewing unless --live is set."""
    args = parse_args()

    try:
        course_id, kind, item_id = parse_canvas_url(args.url)
    except ValueError as err:
        raise SystemExit(str(err))

    global headers
    headers = {"Authorization": f"Bearer {load_canvas_token()}"}

    total_start = time.time()
    live = args.live

    print("Starting autograder...")
    if live:
        print("Mode: LIVE (grades will be posted to Canvas)")
    else:
        print("Mode: dry run (nothing will be posted; use --live to post grades)")

    assignment_id = resolve_assignment_id(course_id, kind, item_id)
    if assignment_id is None:
        print("Could not determine the assignment. Exiting.")
        return

    assignment_name = get_assignment_name(course_id, assignment_id)
    print(f"Grading submissions for assignment: {assignment_name} (ID: {assignment_id})")
    print("Fetching submissions...")

    fetch_start = time.time()
    submissions = get_submissions(course_id, assignment_id)
    fetch_elapsed = time.time() - fetch_start

    if submissions is None:
        print("Failed to fetch submissions. Exiting.")
        print("\nTime Taken:")
        print(f"  Fetching: {fetch_elapsed:>7.2f} seconds")
        print(f"  Total: {time.time() - total_start:>7.2f} seconds")
        return

    print(f"Processing {len(submissions)} submissions...")

    graded_count = 0
    already_graded_count = 0
    below_threshold_count = 0

    grade_start = time.time()

    for sub in submissions:
        user_name = sub.get("user", {}).get("name", "Unknown")

        # Skip if already graded
        if sub.get("grade") is not None:
            print(f"Skipping {user_name} (already graded with grade: {sub['grade']})")
            already_graded_count += 1
            continue

        submission_text = sub.get("body", "")
        word_count = count_words(submission_text)

        print(f"Checking {user_name} (word count: {word_count})...")

        if word_count >= args.min_words:
            success = grade_submission(
                sub, course_id, assignment_id, args.points, live
            )
            if success:
                if live:
                    print(f"Graded {user_name} with {args.points} points")
                else:
                    print(f"Would grade {user_name} with {args.points} points")
                graded_count += 1
            else:
                print(f"Failed to grade {user_name}")
        else:
            print(f"Below word count threshold, skipping {user_name}")
            below_threshold_count += 1

        time.sleep(0.5)  # avoid rate limits

    grade_elapsed = time.time() - grade_start

    print("\nGrading Summary:")
    if live:
        print("Mode: LIVE")
    else:
        print("Mode: dry run (nothing was posted)")
    print(f"Total submissions: {len(submissions)}")
    if live:
        print(f"Graded this run: {graded_count}")
    else:
        print(f"Would grade this run: {graded_count}")
    print(f"Already graded: {already_graded_count}")
    print(f"Below threshold: {below_threshold_count}")
    if live:
        print(f"Total graded on Canvas: {graded_count + already_graded_count}")
    else:
        print(f"Total graded on Canvas: {already_graded_count}")

    total_elapsed = time.time() - total_start
    print("\nTime Taken:")
    print(f"  Fetching: {fetch_elapsed:>7.2f} seconds")
    print(f"  Grading: {grade_elapsed:>7.2f} seconds")
    print(f"  Total: {total_elapsed:>7.2f} seconds")


if __name__ == "__main__":
    main()

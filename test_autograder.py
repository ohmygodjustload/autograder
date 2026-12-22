import pytest
from unittest.mock import Mock, patch

import autograder
from autograder import count_words, parse_canvas_url


ASSIGNMENT_URL = (
    "https://uwlac.instructure.com/courses/870272/assignments/10548552"
)
DISCUSSION_URL = (
    "https://uwlac.instructure.com/courses/870272/discussion_topics/55"
)
LONG_POST = "<p>" + " ".join(["word"] * 120) + "</p>"


def _response(status=200, payload=None, text=""):
    response = Mock()
    response.status_code = status
    response.json.return_value = {} if payload is None else payload
    response.text = text
    response.links = {}
    return response


class TestCountWordsNullAndEmpty:
    def test_none_input(self):
        assert count_words(None) == 0

    def test_empty_string(self):
        assert count_words("") == 0

    def test_whitespace_only(self):
        assert count_words("   \n\t  ") == 0


class TestCountWordsThreshold:
    def test_exact_100_words(self):
        text = " ".join(["word"] * 100)
        assert count_words(text) == 100

    def test_99_words(self):
        text = " ".join(["word"] * 99)
        assert count_words(text) == 99


class TestCountWordsHTML:
    def test_adjacent_p_tags_not_fused(self):
        assert count_words("<p>Hello</p><p>World</p>") == 2

    def test_nested_tags(self):
        assert count_words("<div><span>one</span> <b>two</b></div>") == 2

    def test_nbsp_entities(self):
        assert count_words("Hello&nbsp;&nbsp;&nbsp;world") == 2

    def test_amp_entity(self):
        # "&" alone is not alphanumeric, so it's filtered out
        assert count_words("bread &amp; butter") == 2


class TestCountWordsURLs:
    def test_url_stripped(self):
        assert count_words("Visit https://example.com/a/b/c for info") == 3

    def test_url_only(self):
        assert count_words("https://example.com/long/path/here") == 0

    def test_http_url(self):
        assert count_words("See http://example.com please") == 2


class TestCountWordsPunctuation:
    def test_punctuation_only_tokens(self):
        assert count_words("... --- *** !!!") == 0

    def test_hyphenated_words(self):
        assert count_words("well-known self-sustaining") == 2

    def test_colon_in_time(self):
        # "10:30" stays as a single token
        assert count_words("Meet at 10:30 today") == 4


class TestCountWordsWhitespace:
    def test_newlines(self):
        assert count_words("Line1\nLine2\n\nLine3") == 3

    def test_tabs(self):
        assert count_words("one\ttwo\t\tthree") == 3

    def test_multiple_spaces(self):
        assert count_words("one   two     three") == 3


class TestCountWordsInternational:
    def test_accented_characters(self):
        assert count_words("café résumé naïve") == 3

    def test_chinese_characters(self):
        # Each character cluster separated by spaces counts as a word
        assert count_words("你好 世界") == 2


class TestCountWordsIntegration:
    def test_mixed_html_urls_punctuation(self):
        text = (
            "<p>This is a <b>test</b> submission.</p>"
            "<p>Visit https://example.com/page for more info!</p>"
            "<p>Some well-known facts: the café was open...</p>"
        )
        # "This is a test submission" = 5
        # "Visit for more info" = 4 (URL stripped)
        # "Some well-known facts the café was open" = 7
        assert count_words(text) == 16

    def test_100_real_words_with_html(self):
        words = " ".join(f"word{i}" for i in range(105))
        text = f"<div><p>{words}</p><p>https://example.com/pad</p><p>--- ... !!!</p></div>"
        assert count_words(text) == 105


class TestParseCanvasUrl:
    def test_assignment_url(self):
        assert parse_canvas_url(ASSIGNMENT_URL) == (870272, "assignments", 10548552)

    def test_discussion_url(self):
        assert parse_canvas_url(DISCUSSION_URL) == (870272, "discussion_topics", 55)

    def test_trailing_slash(self):
        assert parse_canvas_url(ASSIGNMENT_URL + "/") == (
            870272,
            "assignments",
            10548552,
        )

    def test_query_string(self):
        assert parse_canvas_url(DISCUSSION_URL + "?module_item_id=9") == (
            870272,
            "discussion_topics",
            55,
        )

    def test_malformed_url(self):
        with pytest.raises(ValueError, match="must look like"):
            parse_canvas_url("https://uwlac.instructure.com/courses/870272")

    def test_wrong_site(self):
        with pytest.raises(ValueError, match="uwlac.instructure.com"):
            parse_canvas_url(
                "https://canvas.example.com/courses/870272/assignments/10548552"
            )


class TestDiscussionLookup:
    def test_graded_discussion_returns_assignment_id(self):
        response = _response(payload={"assignment_id": 10548552})
        with patch("autograder.requests.get", return_value=response) as get:
            assignment_id = autograder.resolve_assignment_id(
                870272, "discussion_topics", 55
            )
        assert assignment_id == 10548552
        get.assert_called_once()
        assert get.call_args.args[0].endswith(
            "/courses/870272/discussion_topics/55"
        )

    def test_ungraded_discussion_returns_none(self, capsys):
        response = _response(payload={"assignment_id": None})
        with patch("autograder.requests.get", return_value=response):
            assignment_id = autograder.resolve_assignment_id(
                870272, "discussion_topics", 55
            )
        assert assignment_id is None
        assert "not graded" in capsys.readouterr().out


class TestGradingRequests:
    def setup_method(self):
        autograder.headers = {"Authorization": "Bearer fake-token"}

    def test_dry_run_makes_no_put(self, monkeypatch):
        monkeypatch.setenv("CANVAS_TOKEN", "fake-token")
        submission = {
            "user_id": 1,
            "user": {"name": "Alex"},
            "grade": None,
            "body": LONG_POST,
        }

        def fake_get(url, headers=None, params=None, timeout=None):
            if url.endswith("/submissions"):
                return _response(payload=[submission])
            return _response(payload={"name": "Discussion 1"})

        monkeypatch.setattr(
            "sys.argv", ["autograder.py", ASSIGNMENT_URL]
        )
        with patch("autograder.requests.get", side_effect=fake_get), patch(
            "autograder.requests.put"
        ) as put, patch("autograder.time.sleep"):
            autograder.main()

        put.assert_not_called()

    def test_live_put_uses_assignment_url_and_score(self):
        submission = {"user_id": 42, "user": {"name": "Alex"}}
        response = _response(status=200)
        with patch("autograder.requests.put", return_value=response) as put:
            ok = autograder.grade_submission(
                submission, 870272, 10548552, 2, True
            )
        assert ok is True
        put.assert_called_once()
        assert put.call_args.args[0] == (
            "https://uwlac.instructure.com/api/v1/courses/870272/"
            "assignments/10548552/submissions/42"
        )
        assert put.call_args.kwargs["json"] == {
            "submission": {"posted_grade": "2"}
        }
        assert put.call_args.kwargs["timeout"] == 30

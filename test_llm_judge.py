from llm_judge import parse_judge


def test_normal_grade():
    score, reason = parse_judge("4\nGood answer")
    assert score == 4
    assert reason == "Good answer"
def test_empty_reply():
    score, reason = parse_judge("")
    assert score == 0
    assert reason == ""


def test_no_number():
    score, reason = parse_judge("Score: 4\nGood")
    assert score == 0
import pytest
from test_fw import validate_transcript

VALID = """BOOT
TEST:uart:PASS
TEST:memory:PASS
TEST:statemachine:PASS
TEST:systick:PASS
TEST:hardfault:PASS
DONE
"""


def test_valid_transcript():
    assert validate_transcript(VALID) is True


def test_failure_marker_is_structurally_valid():
    defect_output = VALID.replace(
        "TEST:memory:PASS",
        "TEST:memory:FAIL"
    )
    assert validate_transcript(defect_output) is True


@pytest.mark.parametrize("bad_output", [
    VALID.replace("TEST:memory:PASS\n", ""),
    VALID.replace(
        "TEST:uart:PASS\n",
        "TEST:uart:PASS\nTEST:uart:PASS\n"
    ),
    VALID.replace(
        "TEST:memory:PASS\nTEST:statemachine:PASS",
        "TEST:statemachine:PASS\nTEST:memory:PASS"
    ),
    VALID.replace("DONE\n", ""),
    VALID.replace("BOOT\n", ""),
])
def test_invalid_transcripts_are_rejected(bad_output):
    with pytest.raises(AssertionError):
        validate_transcript(bad_output)

from pathlib import Path

from stl_parser import parse
from stl_parser.schema import load_profile, validate_against_profiles


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "docs" / "schemas" / "runekiln" / "stl-k.stl.profile"


def validate(source: str):
    return validate_against_profiles(parse(source), load_profile(str(PROFILE)))


COMMON = (
    'workspace_id="workspace_1", project_id="project_1", '
    'assessment_type="project-baseline", input_hash="sha256:' + "a" * 64 + '", '
    'event_id="evt_assessment_1", correlation_id="assessment:project_1", '
    'author="project-manager", timestamp="2026-08-28T00:00:00Z", '
    'provenance="verified", confidence=0.95, visibility="procedural", '
    'sensitivity="internal", profile_version="stl-k/0.1"'
)


def test_assessment_request_authorizes_one_named_assessor():
    result = validate(
        '[runekiln:AssessmentRequest_project_1] -> [runekiln:Project_project_1] '
        '::mod(action="request_assessment", outcome="pending", assessor_id="assessor_1", '
        'authorization="authorized", source="git://repo/main/brief.md", '
        'content_hash="sha256:' + "b" * 64 + '", immutability="immutable", ' + COMMON + ')'
    )
    assert result.is_valid, [error.message for error in result.errors]


def test_assessment_result_requires_bound_payload_and_evidence():
    valid = validate(
        '[runekiln:AssessmentRequest_project_1] -> [runekiln:Project_project_1] '
        '::mod(action="request_assessment", outcome="pending", assessor_id="assessor_1", '
        'authorization="authorized", source="git://repo/main/brief.md", '
        'content_hash="sha256:' + "b" * 64 + '", immutability="immutable", '
        + COMMON.replace('event_id="evt_assessment_1"', 'event_id="evt_assessment_request_1"') + ')\n'
        '[runekiln:AssessmentResult_project_1] -> [runekiln:Project_project_1] '
        '::mod(action="report_assessment", outcome="pass", assessor_id="assessor_1", '
        'authorization="authorized", authorization_ref="evt_assessment_request_1", '
        'assessment_evidence_ref="evt_assessment_request_1", assessment_payload="{\\"work\\":[]}", '
        + COMMON.replace('event_id="evt_assessment_1"', 'event_id="evt_assessment_result_1"') + ')'
    )
    missing = validate(
        '[runekiln:AssessmentResult_project_1] -> [runekiln:Project_project_1] '
        '::mod(action="report_assessment", outcome="pass", assessor_id="assessor_1", '
        'authorization="authorized", ' + COMMON + ')'
    )
    assert valid.is_valid, [error.message for error in valid.errors]
    assert not missing.is_valid
    assert {error.field for error in missing.errors} >= {"authorization_ref", "assessment_evidence_ref", "assessment_payload"}


def test_assessment_scope_and_hashes_are_mandatory():
    result = validate(
        '[runekiln:AssessmentRequest_project_1] -> [runekiln:Project_project_1] '
        '::mod(action="request_assessment", outcome="pending", assessor_id="assessor_1", '
        'authorization="authorized", event_id="evt_bad", correlation_id="assessment:project_1", '
        'author="project-manager", timestamp="2026-08-28T00:00:00Z", provenance="verified", '
        'confidence=0.95, visibility="procedural", sensitivity="internal", profile_version="stl-k/0.1")'
    )
    assert not result.is_valid
    assert {error.field for error in result.errors} >= {"workspace_id", "project_id", "input_hash", "source", "content_hash", "immutability"}

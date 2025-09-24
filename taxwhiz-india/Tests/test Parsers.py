from taxwhiz.parsers import parse_form16


def test_parse_form16_smoke(tmp_path):
    # minimal smoke test with empty PDF skipped in CI; placeholder
    assert callable(parse_form16)

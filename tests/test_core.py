from dnswarden.core import compile_hosts, parse_domains


def test_compile_hosts_dedupes_comments():
    text = "0.0.0.0 ads.example # comment\ntracker.example\n"
    assert parse_domains(text) == {"ads.example", "tracker.example"}
    assert compile_hosts([text, text]).count("ads.example") == 1

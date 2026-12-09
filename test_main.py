import os
import subprocess
import sys
import tempfile


EXPECTED = "Short SOL for Dec 10 on a hot Nov CPI at 13:30 UTC reviving ETF redemptions; call print $58.88, disproved by a trade reaching $63.27."


def run_once():
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, "entry.txt")
        env = dict(os.environ)
        env["OUTPUT"] = out
        subprocess.run([sys.executable, "main.py"], check=True, env=env)
        with open(out, encoding="utf-8") as f:
            return f.read()


def test_gate_and_exact():
    text = run_once()
    assert 1 <= len(text) <= 160, len(text)
    assert text == EXPECTED
    assert "\n" not in text
    assert text.strip() == text
    assert text.encode("utf-8").decode("utf-8") == text
    assert "13:30 UTC" in text and "CPI" in text and "ETF redemptions" in text


def test_deterministic():
    assert run_once() == run_once() == EXPECTED


if __name__ == "__main__":
    test_gate_and_exact()
    test_deterministic()
    print("test_main.py OK", len(EXPECTED), "chars")

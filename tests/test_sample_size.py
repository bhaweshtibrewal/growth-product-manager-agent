import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/growth-product-manager-agent/scripts/sample_size.py"
spec = importlib.util.spec_from_file_location("sample_size", P)
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)


def test_reference_example_about_94():
    assert 94 <= ss.per_arm(0.40, 0.60) <= 95


def test_small_lift_needs_far_more():
    assert ss.per_arm(0.40, 0.45) > 1000


def test_mde_round_trip():
    t = ss.mde(0.40, 95)
    assert 0.58 < t < 0.62
    assert ss.per_arm(0.40, t) <= 95


def test_bad_rates_rejected():
    for args in ((0.4, 0.4), (0, 0.5), (0.5, 1.2)):
        try:
            ss.per_arm(*args)
        except ValueError:
            continue
        raise AssertionError(args)


def test_cli_verdict(capsys=None):
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert ss.main(["n", "--base", "0.4", "--target", "0.45", "--monthly", "40"]) == 0
    assert "too little traffic" in buf.getvalue()


def cli(*args):
    import contextlib, io
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = ss.main(["n", "--base", "0.4", "--target", "0.6", "--profile", "/none/profile.md", *args])
    return code, out.getvalue()


def test_no_traffic_is_a_verdict_not_silence():
    code, out = cli("--monthly", "0")
    assert code == 0 and "VERDICT: too little traffic" in out, out
    assert "VERDICT" not in cli()[1] and "VERDICT" not in cli("--monthly", "1000")[1]


def test_impossible_traffic_alpha_and_power_are_errors():
    for args in (("--monthly", "-100"), ("--monthly", "nan"), ("--alpha", "1.5"), ("--alpha", "5"), ("--power", "80")):
        code, out = cli(*args)
        assert code == 2 and "error" in out and "per arm" not in out, (args, out)

from release_tools import bump_patch


def test_bump_patch():
    assert bump_patch("7.4.0") == "7.4.1"

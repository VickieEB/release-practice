def bump_patch(version):
    major, minor, patch = [int(p) for p in version.strip().split(".")]
    return f"{major}.{minor}.{patch + 1}"

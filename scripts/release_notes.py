import subprocess
import sys


def commits_between(old_tag, new_tag):
    """Return the commit titles between two tags."""
    result = subprocess.run(
        ["git", "log", f"{old_tag}..{new_tag}", "--pretty=format:%s"],
        capture_output=True, text=True, check=True,
    )
    return [line for line in result.stdout.splitlines() if line.strip()]


def main():
    old_tag, new_tag = sys.argv[1], sys.argv[2]
    groups = {"Features": [], "Fixes": [], "Other": []}
    for title in commits_between(old_tag, new_tag):
        if title.startswith("feat"):
            groups["Features"].append(title)
        elif title.startswith("Fix"):
            groups["Fixes"].append(title)
        else:
            groups["Other"].append(title)

    print(f"# Release notes {new_tag}\n")
    for heading, items in groups.items():
        if items:
            print(f"## {heading}")
            for item in items:
                print(f"- {item}")
            print()


if __name__ == "__main__":
    main()

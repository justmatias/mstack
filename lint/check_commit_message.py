import argparse
import re
import subprocess
import sys
from pathlib import Path

COMMIT_TYPES = (
    "build",
    "chore",
    "ci",
    "docs",
    "feat",
    "fix",
    "perf",
    "refactor",
    "style",
    "test",
)
MAX_SUBJECT_LENGTH = 72
SUBJECT = re.compile(r"(?P<type>[a-z]+)(?:\([a-z0-9-]+\))?!?: \S.*")
GENERATED_SUBJECT = re.compile(r'^(?:Merge |Revert "|fixup! |squash! |amend! )\S')


def find_message_problems(message: str) -> list[str]:
    lines = message.splitlines()
    if not lines:
        return ["Write a commit subject."]

    subject = lines[0]
    if GENERATED_SUBJECT.match(subject):
        return []

    problems = []
    match = SUBJECT.fullmatch(subject)
    if match is None:
        problems.append(
            "Use a Conventional Commit subject such as 'fix: handle errors'."
        )
    elif match["type"] not in COMMIT_TYPES:
        problems.append(f"Use a commit type from {', '.join(COMMIT_TYPES)}.")
    if len(subject) > MAX_SUBJECT_LENGTH:
        problems.append(
            f"Keep the subject to {MAX_SUBJECT_LENGTH} characters or fewer."
        )
    if subject.endswith("."):
        problems.append("Remove the trailing period from the subject.")
    if len(lines) > 1 and lines[1]:
        problems.append("Separate the subject from the body with a blank line.")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a Conventional Commit message.")
    parser.add_argument("message_file", type=Path)
    arguments = parser.parse_args()
    cleaned = subprocess.run(
        ["git", "stripspace", "--strip-comments"],
        input=arguments.message_file.read_bytes(),
        stdout=subprocess.PIPE,
        check=True,
    )
    problems = find_message_problems(cleaned.stdout.decode("utf-8"))
    for problem in problems:
        sys.stderr.write(f"{problem}\n")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())

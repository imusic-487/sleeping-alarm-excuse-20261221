"""Funniest excuse for sleeping through your alarm.

Candidates considered while writing this: dreaming the whole commute and
having the body file it as done; setting the alarm an hour early as a trick
and then outsmarting myself back to sleep; saying "five more minutes" to
nobody and taking the silence as approval; telling the alarm "in a minute"
like it was my mum. The winner has the most believable detail (the phone
charging in another room, so the alarm arrives muffled through a wall) and
the fastest payoff: the neighbor I blamed does not exist.
"""

import os

EXCUSE = (
    "Mmph, sorry — phone was charging in the kitchen, alarm came through "
    "the wall, I blamed my neighbor and rolled over. I live alone."
)


def candidate_paths():
    paths = []
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        paths.append(os.path.join(output_dir, "entry.txt"))
    paths.append(os.path.join("/output", "entry.txt"))
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(repo_dir, "output", "entry.txt"))
    return paths


def normalized_excuse():
    """Collapse any stray whitespace so the entry is always one clean line."""
    excuse = " ".join(EXCUSE.split())
    if not 1 <= len(excuse) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(excuse)}")
    return excuse


def main():
    # Fixed "\n" (not os.linesep) keeps the bytes identical on every run.
    data = (normalized_excuse() + "\n").encode("utf-8")
    last_error = None
    for path in candidate_paths():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as handle:
                handle.write(data)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()

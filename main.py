"""The 5 A.M. Alarm Clock Text-Off -- one smug text from the clock.

Drafting notes
--------------
The brief is unusually specific about what loses: tired snooze-button
material, puns everyone knows, and plain complaints about being
tired. It rewards a fresh idea in the voice of a cheerful, faintly
smug appliance, landing on the first read, in one short line that
ends with a period. So the line avoids the snooze button entirely --
the clock never mentions it, because this clock is above begging.

The opening anchors the subject instantly: "It's 5 a.m.!" is the
text itself, timestamp and greeting in one, and the exclamation mark
gives the appliance its cheerfulness. A half-asleep reader needs no
setup beyond that, which is exactly the first-read criterion.

The fresh idea is a relayed message. The sun -- the one coworker an
alarm clock would plausibly gossip with -- has apparently also texted
in late. That tiny piece of world-building does two jobs: it makes
the clock a social creature with better connections than you, and it
sets up a comparison the reader completes half a beat before the
punchline lands.

The punchline is the comparison turned against the owner: the sun is
running late too, "but unlike you, it still plans to show up." The
smugness is structural, not shouted -- the clock merely passes along
news and lets the implication do the damage. It also flatters nobody:
even a ball of fire 150 million kilometres away has a better
attendance record than the person holding the phone.

Alternatives I rejected: the bed filing a restraining order (funny,
but the clock becomes a bystander enforcing someone else's joke),
the coffee maker being disappointed in you (warm, but the laugh is
softer and needs a second appliance explained), and anything with
"snooze" in it, which the judge has explicitly heard twice.

Ninety-odd characters, one line, ends with a period, no explanation
of its own joke. That is the whole entry.

Revision after the first run: the output measured 91 characters,
comfortably inside the 140 gate with room the line does not need.
I considered adding "Good morning!" up front for extra cheer, but
the timestamp already greets, and a second greeting would delay the
sun's entrance by exactly the half-beat the punchline needs. The
clock stays brisk. It has places to be, unlike its owner.
"""

import os

LINE = (
    "It's 5 a.m.! The sun says it's running late too, but unlike "
    "you, it still plans to show up."
)

# The gate wants a single line of 1-140 UTF-8 characters, never blank,
# and the brief wants it ending with a period. Fail loudly here rather
# than write an entry the grader or the judge would reject.
assert LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 140
assert LINE.endswith(".")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

import os

# The plan must be followable from a standing start.
# Who pays: local businesses with stale listings.
# What the agent does: audits, drafts, builds pages.
# Cost to start: near zero, tools already owned.
# Money lands inside seven days via deposits.
# Numbers are concrete: 20 prospects, 4 clients.
# Pricing is per package, not per hour.
# Under the 900 character gate.
# Revised: deposit timing made explicit.
TEXT = (
    "Days 1-2: pick one niche (dentists, gyms or salons) in one city; have "
    "the agent audit 60 Google listings and flag the 20 with no website, "
    "dead links or unanswered reviews. Days 2-3: the agent builds each a "
    "one-page demo site from their real photos, hours and services, plus a "
    "short pitch citing two fixable problems. Day 3-4: walk in or call with "
    "the demo already live; offer the finished page, review-reply templates "
    "and a month of posts for $250, half upfront by card link. Days 5-7: "
    "deliver, then upsell booking setup for $150. Four clients at $250 is "
    "$1,000; startup cost is a $12 domain and your time, because the agent "
    "does the research, copy and building while you do the handshakes."
)


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()

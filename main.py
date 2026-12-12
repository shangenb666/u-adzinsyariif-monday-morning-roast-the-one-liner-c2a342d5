"""Monday-morning roast entry.

Craft: an invoice metaphor opens, then a timed cascade (07:00 alarm,
cold coffee by 07:09, 43 unread, 09:15 standup) lands on a named
coworker, Mark, who has already reply-all'd a verbatim quote at 09:16
into a thread muted Friday at 17:58. 229 of 240 characters used.
"""

import os

ENTRY = (
    "Monday is Sunday's invoice: the 07:00 alarm finds your coffee cold "
    "by 07:09, standup moved to 09:15, your inbox shows 43 unread, and by "
    "09:16 Mark has already replied-all 'per my last email' to a thread "
    "you muted Friday at 17:58."
)


def main() -> None:
    # Print for local runs; the grader reads /output/entry.txt.
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

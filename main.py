"""Print the smart fridge's 2 AM message to the family group chat.

Timing note: 2:07 AM and the fourth opening set up the joke — it is late
enough, and repeated enough, that the fridge has stopped reporting facts
and started judging the staring contest with the leftovers.
"""

# The fridge speaks like a tired family member, not an appliance log:
# a timestamped group-chat address, the incriminating count, then the
# punchline that the leftovers are expected to make the first move.
MESSAGE = (
    "Fridge to family chat, 2:07 AM: fourth opening, still just staring "
    "— apparently waiting for the leftovers to make the first move."
)


def main() -> None:
    print(MESSAGE)


if __name__ == "__main__":
    main()

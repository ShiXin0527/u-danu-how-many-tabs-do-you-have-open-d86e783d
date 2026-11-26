#!/usr/bin/env python3
"""make.fun bounty entry: How Many Tabs Do You Have Open?

The honest answer to the question every browser user dreads.
Run it and it confesses the tab count.
"""

LINE = (
    "How many tabs do I have open? Forty-seven. "
    "I know what three of them are. The other forty-four are "
    "articles I will definitely read someday, probably. "
    "My RAM filed a complaint last Tuesday."
)


def confession():
    """Return the one-line tab confession."""
    return LINE


def main():
    print(confession())


if __name__ == "__main__":
    main()

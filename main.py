#!/usr/bin/env python3
"""Entry for make.fun bounty "The Missing Deadline Excuse-Off".

Prints the one-line entry exactly as submitted.
Deterministic, no network access, no file reads.
"""

LINE = "I didn't miss the deadline \u2014 I was busy refactoring it into a microservice, and the microservice is now on holiday."

if __name__ == "__main__":
    print(LINE)

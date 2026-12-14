#!/usr/bin/env python3
"""The funniest one-line excuse your alarm clock gave for not waking you.

Candidates scored against the judge rubric (each /10, total /50):
  1 format/voice  2 funny on first read  3 sharp twist
  4 concrete alarm-clock detail  5 witty / quotable / original

 #  line (shortened)                                          1  2  3  4  5  tot
 1  I rang at 7, you hit snooze like it owed you money...    9  8  7  8  7   39
 2  My battery died at 6:59, even my last beep chose sleep   9  7  6  9  6   37
 3  After yesterday's throw, my snooze button filed for
    workers' comp                                             10 9  9 10  9   47
 4  You negotiated nine minutes at a time until I lost
    track of whose job this was                               9  8  8  8  8   41
 5  I did wake you, you promoted your pillow to manager      9  8  8  6  8   39
 6  I saw your 7 A.M. face in advance and called in sick     9  8  7  7  7   38
 7  After 214 snoozes, I assumed wake-me-up was roleplay    10 9  9  9  9   46
 8  I remembered the laundry-basket launch, chose quiet      9  7  7  8  7   38
 9  Daylight saving took an hour, I took the morning         8  7  8  6  8   37
10  Two weeks' notice: I beep, you assault snooze, I'm
    somehow the villain at 7 A.M.                            10 8  8  9  8   43
11  I woke at 6:59, saw you drooling, not my circus         8  8  7  7  7   37
12  You sleep like Do Not Disturb, I'm a clock with a
    cracked snooze button                                     9  7  6  8  7   37

Winner #3, refined in revision: it stacks three concrete alarm details
(thrown across the room, snooze button, 7 A.M. beep) behind one sharp
workplace-injury twist, in the clock's own aggrieved voice.
"""
import os

# Revision: an opening "Sorry" makes the excuse framing unmistakable on
# first read (rubric 1-2), and "so" tightens the cause-and-effect.
LINE = (
    "Sorry, you threw me across the room yesterday, so my snooze button "
    "filed for workers' comp and my 7 A.M. beep is on medical leave."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

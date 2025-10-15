import csv
import curses
from functools import cmp_to_key
import sys


def read_list(fpath):
    with open(fpath, newline="") as f:
        reader = csv.reader(f)
        return list(tuple(row) for row in reader)


def write_list(fpath, ls):
    with open(fpath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(ls)


def compareTuples(stdscr, t1, t2):
    stdscr.clear()
    stdscr.addstr(
        "↑ " + ",\n  ".join(t1) + "\n\nOR\n\n" + "↓ " + ",\n  ".join(t2) + "\n\n"
    )
    stdscr.addstr("(↑/w) or (↓/s) Which do you prefer?")
    stdscr.refresh()
    while True:
        k = stdscr.getkey()
        if k == "KEY_UP" or k == "w":
            return True
        elif k == "KEY_DOWN" or k == "s":
            return False


class ListComparison:
    def __init__(self, ls):
        self.ls = ls
        self.matrix = [dict() for i in ls]

    def compare(self, stdscr, i, j):
        if i == j:
            return 0
        if j in self.matrix[i]:
            return -1 if self.matrix[i][j] else 1
        else:
            r = compareTuples(stdscr, self.ls[i], self.ls[j])
            self.matrix[i][j] = r
            self.matrix[j][i] = not r
            # apply transitivity
            for k, v in self.matrix[j].items():
                if v == r:
                    self.matrix[i][k] = r
                    self.matrix[k][i] = not r
            for k, v in self.matrix[i].items():
                if v != r:
                    self.matrix[j][k] = not r
                    self.matrix[k][j] = r

            return -1 if r else 1


def main(stdscr):
    if len(sys.argv) != 3:
        return
    else:
        rl = read_list(sys.argv[1])
    lc = ListComparison(rl)

    s = sorted(
        list(range(len(rl))), key=cmp_to_key(lambda i, j: lc.compare(stdscr, i, j))
    )
    wl = [rl[i] for i in s]
    write_list(sys.argv[2], wl)


if __name__ == "__main__":
    curses.wrapper(main)

# Part of the "Copy Reminders List" shortcut. Runs twice:
# first to list your Reminders lists, then to format the one you picked.
import os
import sys

INDENT = '    '          # indent for subtasks
BULLET = '- '            # prefix for every item
SHOW_LIST_NAME = True    # list name on the first line


def clean(s):
    return ' '.join(s.split())


def norm(s):
    return clean(s).casefold()


def main():
    text = ''
    for arg in sys.argv[1:]:
        if os.path.isfile(arg):
            with open(arg, encoding='utf-8-sig', errors='replace') as f:
                arg = f.read()
        text += arg + '\n'

    picked, rows, names = None, [], {}
    for line in text.splitlines():
        parts = [clean(p) for p in line.split('||', 3)]
        if parts[0] == 'P' and len(parts) > 1:      # P||picked list
            picked = parts[1]
        elif parts[0] == 'R' and len(parts) == 4:   # R||list||parent||title
            rows.append(parts[1:])
            if parts[1]:
                names.setdefault(norm(parts[1]), parts[1])

    if not rows:
        return 'Error: no reminders received (%d inputs)' % len(sys.argv[1:])
    if picked is None:
        return '\n'.join(sorted(names.values(), key=str.lower))
    if norm(picked) not in names:
        return 'Error: list not found: ' + (picked or '(none picked)')

    mine = [(p, t) for l, p, t in rows if norm(l) == norm(picked) and t]
    tops = [t for p, t in mine if not p]
    keys = set(norm(t) for t in tops)
    children = {}
    for p, t in mine:
        if p and norm(p) in keys:
            children.setdefault(norm(p), []).append(t)
        elif p:                                     # its parent is completed
            tops.append(t)

    out = [names[norm(picked)]] if SHOW_LIST_NAME else []
    for t in tops:
        out.append(BULLET + t)
        out += [INDENT + BULLET + c for c in children.pop(norm(t), [])]
    return '\n'.join(out)


sys.stdout.write(main())

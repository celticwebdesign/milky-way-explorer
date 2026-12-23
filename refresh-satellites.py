#!/usr/bin/env python3
"""Puts the latest satellite tracking data from CelesTrak into index.html.

  python3 refresh-satellites.py                      fetch and update index.html (changes nothing if anything looks wrong)
  python3 refresh-satellites.py --published VERSION  note which online version now matches index.html

online.json holds the online version last matched, and a fingerprint of the page without its satellite data,
so that the weekly task never overwrites someone else's change or sends out unfinished work.
"""
import datetime, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE, NOTE = os.path.join(HERE, 'index.html'), os.path.join(HERE, 'online.json')
SETS = [('visual', 'b', 100), ('gps-ops', 'p', 24), ('geo', 'g', 400)]  # group, letter used in the page, fewest to accept
BLOCK = re.compile(r'(const SATS = `)([^`]*)(`;)')
ROW = re.compile(r"[0-9A-Z]{1,5}\|[bpg]\|[A-Za-z0-9 ()/.,&+#:'\-\[\]]*\|\d{5}\.\d{8}\|[ +\-]\d{5}[+\-]\d\|[\d .]{55}")

def stop(why):
    print('STOPPED, nothing changed: ' + why); sys.exit(1)

def print_of(page):
    return hashlib.sha256(BLOCK.sub(r'\1\3', page).encode()).hexdigest()

def checksum(line):
    return sum(int(c) if c.isdigit() else c == '-' for c in line[:68]) % 10 == int(line[68])

def fetch(group):
    url = 'https://celestrak.org/NORAD/elements/gp.php?GROUP=%s&FORMAT=tle' % group
    r = subprocess.run(['curl', '-sSf', '-m', '60', url], capture_output=True, text=True)
    if r.returncode: stop('CelesTrak did not answer for %s: %s' % (group, r.stderr.strip()[:200]))
    return [l.rstrip() for l in r.stdout.splitlines() if l.strip()]

def rows(lines, group, letter, fewest):
    out, seen = [], set()
    for i in range(0, len(lines) - 2, 3):
        name, a, b = lines[i].strip(), lines[i + 1], lines[i + 2]
        if not (len(a) == len(b) == 69 and a[:2] == '1 ' and b[:2] == '2 ' and a[2:7] == b[2:7] and checksum(a) and checksum(b)):
            stop('%s data is not in the expected form near "%s"' % (group, name[:40]))
        name = re.sub(r"[^A-Za-z0-9 ()/.,&+#:'\-\[\]]", '', name) if letter == 'b' else ''
        row = '|'.join([a[2:7].strip(), letter, name, a[18:32], a[53:61], b[8:63]])
        if not ROW.fullmatch(row): stop('unexpected row: ' + row[:120])
        if a[2:7] not in seen: seen.add(a[2:7]); out.append(row)
    if len(out) < fewest: stop('only %d satellites in %s' % (len(out), group))
    return out

def day(row):
    e = row.split('|')[3]; return datetime.datetime(2000 + int(e[:2]), 1, 1) + datetime.timedelta(days=float(e[2:]) - 1)

def main():
    page = open(PAGE, encoding='utf-8', newline='').read()
    if len(BLOCK.findall(page)) != 1: stop('the satellite block was not found once in index.html')
    if len(sys.argv) == 3 and sys.argv[1] == '--published':
        json.dump({'version': sys.argv[2], 'page': print_of(page)}, open(NOTE, 'w'), indent=1); print('Noted', sys.argv[2]); return
    if len(sys.argv) > 1: stop('unknown option')
    note = json.load(open(NOTE)) if os.path.exists(NOTE) else {}
    if note.get('page') != print_of(page): stop('index.html has other changes that are not in the online copy yet')
    data = [r for g, k, n in SETS for r in rows(fetch(g), g, k, n)]
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    for no, who in (('25544', 'Space Station'), ('48274', 'Tiangong'), ('20580', 'Hubble')):
        r = next((r for r in data if r.startswith(no + '|b|')), None)
        if not r: stop(who + ' is missing')
        if abs((now - day(r)).days) > 3: stop('%s data is dated %s' % (who, day(r).date()))
    new = BLOCK.sub(lambda m: m[1] + '\n'.join(data) + m[3], page)
    if print_of(new) != print_of(page): stop('the rest of the page would have changed')
    with open(PAGE + '.new', 'w', encoding='utf-8', newline='') as f: f.write(new)
    os.replace(PAGE + '.new', PAGE)
    print('UPDATED index.html: %d satellites, newest data %s UTC' % (len(data), max(map(day, data)).strftime('%d %b %Y %H:%M')))
    print('Online version it should replace: ' + note['version'])

main()

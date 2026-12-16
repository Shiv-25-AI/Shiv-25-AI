"""Refresh a self-contained SVG using GitHub's public contribution calendar."""
from argparse import ArgumentParser
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]
USERNAME = 'Shiv-25-AI'


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.counts = {}
        self.target = None
        self.parts = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('td', 'rect') and a.get('data-date') and a.get('id'):
            self.cells[a['id']] = date.fromisoformat(a['data-date'])
            if a.get('data-count') is not None:
                self.counts[a['id']] = int(a['data-count'])
        if tag == 'tool-tip' and a.get('for'):
            self.target = a['for']
            self.parts = []

    def handle_data(self, data):
        if self.target:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == 'tool-tip' and self.target:
            text = ''.join(self.parts).strip()
            m = re.match(r'(No|[\d,]+) contributions?\b', text)
            if m:
                self.counts[self.target] = 0 if m[1] == 'No' else int(m[1].replace(',', ''))
            self.target = None
            self.parts = []


def parse_calendar(source):
    p = CalendarParser()
    p.feed(source)
    if len(p.cells) < 300:
        raise ValueError('GitHub did not return a complete public calendar; keeping existing assets.')
    missing = set(p.cells) - set(p.counts)
    if missing:
        raise ValueError(f'Missing counts for {len(missing)} calendar days; keeping existing assets.')
    return {day: p.counts[key] for key, day in p.cells.items()}


def streaks(days, today):
    """Use calendar days; permit an unfinished today, never bridge a missing day."""
    longest = run = 0
    previous = None
    for day, count in sorted(days.items()):
        if day > today:
            continue
        run = (run + 1 if previous == day - timedelta(days=1) else 1) if count > 0 else 0
        longest = max(longest, run)
        previous = day
    cursor = today if days.get(today, 0) else today - timedelta(days=1)
    current = 0
    while days.get(cursor, 0) > 0:
        current += 1
        cursor -= timedelta(days=1)
    return current, longest


def render(days, today, owl_source):
    latest = min(max(days), today)
    first = latest - timedelta(days=364)
    days = {d: n for d, n in days.items() if first <= d <= latest}
    current, longest = streaks(days, today)
    total = sum(days.values())
    active = sum(n > 0 for n in days.values())
    owl = re.sub(r'^.*?<svg\b[^>]*>', '', owl_source, count=1, flags=re.S)
    owl = re.sub(r'</svg>\s*$', '', owl)
    body = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="405" viewBox="0 0 1040 405" role="img" aria-labelledby="title desc"><title id="title">The learning owl: public GitHub contribution rhythm</title>''',
            f'<desc id="desc">{total} public contributions, {active} active days, {current} current streak days, {longest} longest streak days in the displayed window. {first} through {latest}. UTC dates.</desc>',
            '''<style>text{font-family:Segoe UI,Arial,sans-serif}.muted{fill:#a6bad3;font-size:13px}.label{fill:#80baff;font-size:13px;letter-spacing:2px}@media (prefers-reduced-motion:no-preference){.owl{animation:bob 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes bob{50%{translate:0 -5px}}}</style><rect width="1040" height="405" rx="20" fill="#0d1d34"/><text x="34" y="38" class="label">THE LEARNING OWL / CONTRIBUTION RHYTHM</text><text x="34" y="77" font-size="26" fill="#eff6ff" font-weight="600">Small steps. A growing body of work.</text>''',
            f'<text x="34" y="104" class="muted">Public calendar · {first:%d %b %Y} – {latest:%d %b %Y} · UTC</text>',
            f'<g transform="translate(934 20) scale(2.0)"><g class="owl">{owl}</g></g>']
    # Sunday-based weeks, matching GitHub's own calendar arrangement.
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    last_month = None
    colors = ['#1c304b', '#244d79', '#327ab3', '#52aed6', '#8ce5f2']
    for day, count in sorted(days.items()):
        col, row = divmod((day-start).days, 7)
        x, y = 67 + col*17, 146 + row*17
        if row == 0 and day.month != last_month:
            body.append(f'<text x="{x}" y="133" class="muted">{day:%b}</text>')
            last_month = day.month
        level = 0 if count == 0 else 1 if count == 1 else 2 if count <= 3 else 3 if count <= 6 else 4
        body.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="3" fill="{colors[level]}"><title>{day}: {count} public contributions</title></rect>')
    for row, label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]:
        body.append(f'<text x="28" y="{156+row*17}" class="muted">{label}</text>')
    body.append('<text x="796" y="284" class="muted">Less</text>')
    for i, color in enumerate(colors):
        body.append(f'<rect x="{832+i*17}" y="273" width="13" height="13" rx="3" fill="{color}"/>')
    body.append('<text x="924" y="284" class="muted">More</text>')
    for i, (value, label) in enumerate([(total,'PUBLIC CONTRIBUTIONS'),(active,'ACTIVE DAYS'),(current,'CURRENT STREAK · DAYS'),(longest,'LONGEST IN WINDOW · DAYS')]):
        x = 34 + i*253
        body.append(f'<text x="{x}" y="333" font-size="29" fill="#80cfff" font-weight="600">{value}</text><text x="{x}" y="356" font-size="11" fill="#a6bad3" letter-spacing=".7">{label}</text>')
    body.append(f'<text x="34" y="387" font-size="11" fill="#8fa7c4">Generated {today:%d %b %Y} UTC · Public activity only · Streaks limited to this calendar window</text></svg>')
    snapshot={'username':USERNAME,'generated_on_utc':str(today),'window_start':str(first),'window_end':str(latest),'total':total,'active_days':active,'current_streak':current,'longest_streak_in_window':longest,'days':{str(d):n for d,n in sorted(days.items())}}
    return ''.join(body), snapshot


def main():
    args = ArgumentParser()
    args.add_argument('--input', type=Path, help='Offline GitHub contribution HTML')
    options = args.parse_args()
    today = datetime.now(timezone.utc).date()
    if options.input:
        source = options.input.read_text(encoding='utf8')
    else:
        request = Request(f'https://github.com/users/{USERNAME}/contributions', headers={'User-Agent': 'Shivam-profile-contribution-card', 'Accept': 'text/html'})
        with urlopen(request, timeout=30) as response:
            source = response.read().decode('utf8')
    days = parse_calendar(source)
    if max(days) < today-timedelta(days=2):
        raise ValueError('Calendar is stale; keeping existing assets.')
    image, snapshot = render(days, today, (ROOT/'assets/owl.svg').read_text(encoding='utf8'))
    for name, content in [('owl-contributions.svg',image),('contributions.json',json.dumps(snapshot,indent=2)+'\n')]:
        path = ROOT/'assets'/name
        temp = path.with_suffix(path.suffix+'.tmp')
        temp.write_text(content,encoding='utf8')
        temp.replace(path)
    print(f'Updated public calendar: {snapshot["total"]} contributions across {snapshot["active_days"]} active days.')


if __name__ == '__main__':
    main()

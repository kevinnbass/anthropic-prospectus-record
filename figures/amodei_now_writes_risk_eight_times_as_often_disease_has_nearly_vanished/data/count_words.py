"""Makes the tables out of saved copies of the pages.
python3 -IB data/count_words.py FOLDER          compares with tables/, the last line is "words: PASS"
python3 -IB data/count_words.py FOLDER --write  writes them
Each text is counted once: title, text and the list of footnotes at the end. The pop-up copies of the footnotes and the menu are left out.
The two links at the foot, "Back to top" and "Privacy policy", are in each text and add four words to its length, none to the two words."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
O = Path(__file__).resolve().parent.parent
A = 'https://darioamodei.com/'
TEXTS = [('S1', 'October 2024', 'Machines of Loving Grace', 'essay/machines-of-loving-grace', 'machines_of_loving_grace.html'),
         ('S2', 'January 2025', 'On DeepSeek and Export Controls', 'post/on-deepseek-and-export-controls', 'on_deepseek_and_export_controls.html'),
         ('S3', 'April 2025', 'The Urgency of Interpretability', 'post/the-urgency-of-interpretability', 'the_urgency_of_interpretability.html'),
         ('S4', 'January 2026', 'The Adolescence of Technology', 'essay/the-adolescence-of-technology', 'the_adolescence_of_technology.html'),
         ('S5', 'June 2026', 'Policy on the AI Exponential', 'post/policy-on-the-ai-exponential', 'policy_on_the_ai_exponential.html'),
         ('S6', 'September 2026', 'We Must Pace the Frontier', 'post/we-must-pace-the-frontier', 'we_must_pace_the_frontier.html'),
         ('S7', 'November 2026', 'We Must Pace the Frontier, Part 2', 'post/we-must-pace-the-frontier-part-2', 'we_must_pace_the_frontier_part_2.html')]
# a word, or a group of words with its forms
MED = {'disease': 'diseases?', 'health': r'health\w*', 'treatment, therapy': r'treatments?|therap\w+', 'cancer': 'cancers?', 'cure': 'cur(?:e|es|ed|ing|able)',
       'illness, patient, sick': r'illness\w*|patients?|sick\w*', 'medical, medicine': 'medic(?:al|ine|ines)'}
DAN = {'risk': 'risks?', 'safe, safety, unsafe': r'(?:un)?safe\w*', 'danger': r'danger\w*', 'threat': r'threat\w*', 'misuse': r'misus\w+', 'harm': r'harm\w*', 'catastrophe': r'catastroph\w+'}
OTHER = {'risk assessment': 'risk assessments?', 'safety, the word alone': 'safety', 'biology': r'biolog\w+|biomedic\w+', 'hope': 'hop(?:e|es|ed|eful|ing)', 'benefit': r'benefi\w+'}
VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}


class Page(HTMLParser):
    def __init__(s):
        super().__init__()
        s.open, s.out, s.article, s.day, s.note, s.notes = [], [], 0, None, None, {}

    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'article':
            s.article = 1
        if t == 'time' and not s.day:
            s.day = a.get('datetime')
        if t in ('p', 'li', 'h1', 'h2', 'h3', 'h4', 'div', 'br', 'section'):
            s.out.append('\n')
            if s.note:
                s.notes[s.note].append('\n')
        if t == 'li' and '__item' in (a.get('class') or '') and (a.get('id') or '').startswith('fn:'):
            s.note = a['id'][3:]
            s.notes[s.note] = []
        if t not in VOID:
            k = a.get('class') or ''
            s.open.append((t, t in ('script', 'style', 'svg', 'nav') or a.get('aria-hidden') == 'true' or 'hidden' in a or 'tooltip' in k
                           or 'data-footnote-ref' in a or a.get('role') == 'doc-backlink' or '__number' in k))

    def handle_endtag(s, t):
        # the parser reports <br/> as a start and an end; an end without a start on the list must not close what is open
        if t == 'article':
            s.article = 0
        if t == 'li':
            s.note = None
        if t in [x for x, _ in s.open]:
            while s.open.pop()[0] != t:
                pass

    def handle_data(s, d):
        if s.article and not any(h for _, h in s.open):
            s.out.append(d)
            if s.note:
                s.notes[s.note].append(d)


def read(p):
    x = Page()
    x.feed(p.read_text(encoding='utf-8'))
    return x


def text(p):
    return re.sub(r'\s*\n\s*', '\n', re.sub(r'[ \t\xa0]+', ' ', ''.join(read(p).out))).strip()


def footnotes(p):
    """number of each footnote, its words, and how often each of its lines stands in the counted text"""
    flat = lambda t: re.sub(r'\s+', '', t)
    x = flat(text(p))
    return [(n, ' '.join(''.join(L).split()), [x.count(flat(q)) for q in ''.join(L).split('\n') if q.strip()]) for n, L in read(p).notes.items()]


def hits(r, t):
    return list(re.finditer(r'(?<![A-Za-z])(?:' + r + r')(?![A-Za-z])', t, re.I))


def rate(n, words):
    return f'{10000 * n / words:.1f}'


def tables(folder):
    X = [text(Path(folder) / f) for *_, f in TEXTS]
    N = [len(re.findall(r"[A-Za-z0-9]+(?:[’'.,-][A-Za-z0-9]+)*", x)) for x in X]
    c = lambda r: [len(hits(r, x)) for x in X]
    d, k = c(MED['disease']), c(DAN['risk'])
    two = [('source_id', 'day', 'title', 'words', 'disease', 'risk', 'disease_per_10000_words', 'risk_per_10000_words', 'address')]
    two += [(i, day, ti, str(n), str(a), str(b), rate(a, n), rate(b, n), A + u) for (i, day, ti, u, _), n, a, b in zip(TEXTS, N, d, k)]
    use = [('source_id', 'word', 'number', 'passage', 'address')]
    for (i, _, _, u, _), x in zip(TEXTS, X):
        for w, r in (('disease', MED['disease']), ('risk', DAN['risk'])):
            for z, m in enumerate(hits(r, x), 1):
                use.append((i, w, str(z), re.sub(r'\s+', ' ', x[max(0, m.start() - 70):m.end() + 50]).strip(), A + u))
    head = ('group', 'word') + tuple('count_' + i for i, *_ in TEXTS) + tuple('per_10000_' + i for i, *_ in TEXTS)
    grp = [head]
    for g, W in (('medicine', MED), ('danger', DAN)):
        rows = {w: c(r) for w, r in W.items()}
        rows['all of them'] = [sum(v[j] for v in rows.values()) for j in range(7)]
        grp += [(g, w) + tuple(map(str, v)) + tuple(rate(a, n) for a, n in zip(v, N)) for w, v in rows.items()]
    for w, r in OTHER.items():
        v = c(r)
        grp.append(('not in a group', w) + tuple(map(str, v)) + tuple(rate(a, n) for a, n in zip(v, N)))
    return {'the_two_words.tsv': two, 'every_use.tsv': use, 'word_groups.tsv': grp}


if __name__ == '__main__':
    bad = 0
    for n, L in tables(sys.argv[1]).items():
        s = '\n'.join('\t'.join(r) for r in L) + '\n'
        if '--write' in sys.argv:
            (O / 'tables' / n).write_text(s, encoding='utf-8')
        elif (O / 'tables' / n).read_text(encoding='utf-8') != s:
            bad += 1
            print('differs:', n)
        print(n, len(L) - 1, 'rows')
    for *_, f in TEXTS:
        L = footnotes(Path(sys.argv[1]) / f)
        twice = [n for n, _, k in L if set(k) != {1}]
        bad += bool(twice)
        print(f, len(L), 'footnotes,', 'not counted once: ' + ', '.join(twice) if twice else 'each counted once')
    print('words: FAIL' if bad else 'words: PASS')
    sys.exit(1 if bad else 0)

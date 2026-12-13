"""Replay the written groups. Run directly to check the edition or --write to make the tables."""
import csv
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading.txt')
DIVIDED = False
POLYPHONY = {}


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table():
    rows = csv.DictReader(text('key.tsv').splitlines(), delimiter='\t')
    return {r['group']: r['letter'] for r in rows}


def segments():
    """Yield physical line fragments. A new run begins after intervening clear text."""
    run = 0
    new = True
    for line in text('transcription.txt').splitlines():
        if line.startswith('#'):
            sheet, number = line.strip('# ()'), 0
            continue
        number += 1
        for part in re.findall(r'[0-9? -]+|[^0-9? -]+', line):
            if not part.strip(' -'):
                continue
            if not re.search(r'\d', part):
                new = True
                continue
            if new:
                run += 1
                new = False
            groups = part.strip(' -').replace(' ', '').split('-')
            assert all(re.fullmatch(r'\d\d\??', g) for g in groups), part
            yield run, f'{sheet}.{number}', groups


def runs():
    out = {}
    for run, _, groups in segments():
        out.setdefault(f'R{run}', []).extend(g.rstrip('?') for g in groups)
    return out


def mechanical():
    key = table()
    return [(name, [[(g, key[g]) for g in groups]]) for name, groups in runs().items()]


def reading():
    body = ' '.join(s for s in text('reading.txt').splitlines() if not s.startswith('#'))
    return {f'R{i}': s for i, s in enumerate(re.findall('⟦([^⟧]+)⟧', body), 1)}


def audit(write):
    key = table()
    rows = ['run\tsheet.line\tgroups\tkey_output']
    for i, line, groups in segments():
        letters = ''.join(key[g.rstrip('?')] for g in groups)
        rows.append(f"R{i}\t{line}\t{'-'.join(groups)}\t{letters}")
    pairs = ['# model: es-modern', '# source: transcription.txt and key.tsv',
             '# note: BREAK separates runs of cipher interrupted by clear text.']
    words = []
    assert list(reading()) == list(runs()) and len(runs()) == 9
    for name, (row,) in mechanical():
        if words:
            pairs.append('BREAK\t?')
        pairs.append('# ' + name)
        pairs.extend(f'{g}\t{v}' for g, v in row)
        phrase = reading()[name]
        # The sole emendation replaces the written 41 (d), never the digit itself.
        literal = phrase.replace('[L]ópez', 'Dópez')
        folded = re.sub('[^a-z]', '', unicodedata.normalize('NFD', literal.lower()))
        assert folded == ''.join(v for g, v in row), name
        words.extend(phrase.split())
    firm = [w for w in words if not re.search(r'[\[{?…]', w)]
    assert len(words) == 14 and len(firm) == 9
    print('Firm:', ' '.join(firm))
    print('Holes:', ' '.join(w for w in words if w not in firm))
    tokens = sum(runs().values(), [])
    assert len(tokens) == 90 and runs()['R7'][5] == '41'
    print(len(tokens), 'groups,', len(set(tokens)), 'types,', len(firm), '/', len(words), 'firm')
    joined = [s for s in pairs if not s.startswith('BREAK')]
    joined[2] = '# note: all surviving groups in order, omitting intervening clear text.'
    for name, data in [('validation.tsv', joined), ('validation-runs.tsv', pairs),
                       ('decryption.tsv', rows)]:
        expected = '\n'.join(data) + '\n'
        if write:
            (ROOT / name).write_text(expected, encoding='utf-8', newline='\n')
        else:
            assert text(name) == expected, name
    if not write:
        profile = json.loads(text('profile.json'))
        outcome = profile['outcome']
        entry, = outcome['texts']
        share = round(len(firm) / len(words), 4)
        assert entry['cipher_words'] == len(words) and entry['holes'] == len(words) - len(firm)
        assert entry['read_share'] == outcome['fraction_read'] == share
        length = profile['documents'][0]['length']
        assert (length['tokens'], length['distinct']) == (len(tokens), len(set(tokens)))


if __name__ == '__main__':
    audit('--write' in sys.argv)

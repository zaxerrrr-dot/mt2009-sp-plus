#!/usr/bin/env python3
"""merge_player_de_names.py - MT2009_PLUS_DE_PLAYER_NAMES_V1 (the owner, 16 November 2026: "serwer names od gracza, to
chyba po niemiecku, wiec mozesz podmienic"): a player's German item names (cache/yohara/tlumaczenia/gracz-de/
item_names_de_gracz.txt, cp1252, "VNUM<TAB>LOCALE_NAME") into our three German name tables:

  linux-port/docker/game/lang/de/item_names.tsv            the server's (UTF-8, vnum<TAB>name; build_server_lang.py
                                                           writes it - run this script again after it)
  linux-port/docker/game/playerbot_i18n/names/item_names_de.txt   the bots' (UTF-8, vnum<TAB>name)
  client-patches/lang/de/keyed.tsv                         the client's ("item<TAB>vnum<TAB>Polish<TAB>German" rows -
                                                           our keyed table wins over keyed_orig.tsv in build_lang_packs.py)

The player's file matches our item_proto (the same newer item set: e.g. 30343 "Dämonenfleisch" = our "Mięso Demona",
where the old official table had another item there). Rules:
  - only vnums of our item_proto (--pl: "vnum<TAB>Polish name" of the test database's player.item_proto);
  - never junk: vnum 2 ("Mt2009"), "Siehe Kommentar" placeholders, empty / unprintable names, a name naming the game;
  - never our own items: the vnums of tools/i18n/de_player_names_keep.txt (one vnum or "a-b" a line) and every vnum
    whose Polish name is one of our own (none of the player's rows is today - checked 17.11.2026);
  - a vnum the player has no row for keeps our name.
Idempotent: the client rows it wrote are replaced (marked by this script's comment block), the rest of keyed.tsv stays.

  python3 tools/i18n/merge_player_de_names.py <player file> --pl <ourpl.tsv> [--repo .]
"""
import argparse
import io
import os
import re

JUNK = re.compile(r'^\s*$|siehe kommentar|mt2009|metin\s*2(?!\d)|gameforge|nonam', re.I)
MARK_BEGIN = '# MT2009_PLUS_DE_PLAYER_NAMES_V1 begin (tools/i18n/merge_player_de_names.py - regenerated, do not edit)'
MARK_END = '# MT2009_PLUS_DE_PLAYER_NAMES_V1 end'


def read_tab(path, enc):
    out = {}
    with io.open(path, encoding=enc, errors='replace') as f:
        for line in f:
            c = line.rstrip('\r\n').split('\t')
            if len(c) >= 2 and c[0].strip().isdigit():
                out[int(c[0])] = c[1]
    return out


def keep_vnums(path):
    keep = set()
    if os.path.exists(path):
        for line in io.open(path, encoding='utf-8'):
            line = line.split('#')[0].strip()
            if not line:
                continue
            a, _, b = line.partition('-')
            keep.update(range(int(a), int(b or a) + 1))
    return keep


def esc(s):
    return s.replace('\\', '\\\\').replace('\t', '\\t').replace('\n', '\\n')


def rewrite_tab(path, enc, header_lines, rows):
    with io.open(path, 'w', encoding=enc, newline='\n') as f:
        for h in header_lines:
            f.write(h + '\n')
        for v in sorted(rows):
            f.write('%d\t%s\n' % (v, rows[v]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('player')
    ap.add_argument('--pl', required=True)
    ap.add_argument('--repo', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    a = ap.parse_args()
    player = read_tab(a.player, 'cp1252')
    pl = read_tab(a.pl, 'utf-8')
    keep = keep_vnums(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'de_player_names_keep.txt'))
    take, skipped = {}, {'not_ours': 0, 'junk': 0, 'keep': 0, 'cp1252': 0}
    for v, name in player.items():
        name = name.strip()
        if v not in pl:
            skipped['not_ours'] += 1
        elif v <= 2 or JUNK.search(name) or '\ufffd' in name:
            skipped['junk'] += 1
        elif v in keep:
            skipped['keep'] += 1
        else:
            try:
                name.encode('cp1252')
            except UnicodeEncodeError:
                skipped['cp1252'] += 1
                continue
            take[v] = name

    # the server's table
    path = os.path.join(a.repo, 'linux-port/docker/game/lang/de/item_names.tsv')
    lines = io.open(path, encoding='utf-8').read().split('\n')
    header = [l for l in lines if l.startswith('#')]
    rows = read_tab(path, 'utf-8')
    changed = sum(1 for v in take if rows.get(v) != take[v])
    rows.update(take)
    if not any('MT2009_PLUS_DE_PLAYER_NAMES_V1' in h for h in header):
        header.append('# MT2009_PLUS_DE_PLAYER_NAMES_V1: the player\'s German names over these (tools/i18n/merge_player_de_names.py)')
    rewrite_tab(path, 'utf-8', header, rows)
    print('server item_names.tsv: %d rows, %d set from the player' % (len(rows), changed))

    # the bots' table
    path = os.path.join(a.repo, 'linux-port/docker/game/playerbot_i18n/names/item_names_de.txt')
    raw = io.open(path, encoding='utf-8').read().split('\n')
    header = [l for l in raw if l.startswith('#') or (l and not l.split('\t')[0].strip().isdigit())]
    rows = read_tab(path, 'cp1252')
    changed = sum(1 for v in take if rows.get(v) != take[v])
    rows.update(take)
    rewrite_tab(path, 'cp1252', header, rows)
    print('bots item_names_de.txt: %d rows, %d set from the player' % (len(rows), changed))

    # the client's keyed rows
    path = os.path.join(a.repo, 'client-patches/lang/de/keyed.tsv')
    text = io.open(path, encoding='utf-8').read()
    if MARK_BEGIN in text:
        text = text[:text.index(MARK_BEGIN)].rstrip('\n') + '\n' + text[text.index(MARK_END) + len(MARK_END):].lstrip('\n')
    block = [MARK_BEGIN]
    for v in sorted(take):
        block.append('item\t%d\t%s\t%s' % (v, esc(pl[v]), esc(take[v])))
    block.append(MARK_END)
    text = text.rstrip('\n') + '\n' + '\n'.join(block) + '\n'
    io.open(path, 'w', encoding='utf-8', newline='\n').write(text)
    print('client keyed.tsv: %d item rows' % len(take))
    print('skipped: %s' % skipped)


if __name__ == '__main__':
    main()

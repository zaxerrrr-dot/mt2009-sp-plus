#!/usr/bin/env python3
"""fill_server_names.py - MT2009_PLUS_TL_FIX_20261120_V1 (the players' reports of 20 November 2026: chest contents,
Dragon Stones, costumes and other items said by the server in Polish to a German client): the server's name tables
(linux-port/docker/game/lang/<code>/item_names.tsv, mob_names.tsv) get every vnum the client's language pack names
and they lack.

build_server_lang.py writes those tables from the official name lists only where the official Polish name is ours, so
our own items (costumes, Yohara items, Dragon Stones with the server's "<stone> (<grade>, <step>)" names ...) had no
name and the server said them in Polish. The client's language packs (tools/lang/build_lang_packs.py --files) name
every vnum of the client's item_proto / mob_proto in every language (own tables, else English). A vnum is taken when:
  - the server table of the language has no name for it,
  - the server's Polish name is the client's one (letters' marks, spaces and case aside) - or it is a Dragon Stone
    (110000-169999: the server names grade and step, the client the stone by its grade only - the vnum's hundreds; the
    step is added for en / de, DS_STEPS),
  - the client's name is a translation (not the Polish one without its marks) and, for a language other than English,
    not just the English one (the server falls back to English by itself).
Written as a marked block at the end of each table (replaced on every run; run it after build_server_lang.py and
merge_player_de_names.py, which rewrite the tables).

  python3 tools/i18n/fill_server_names.py <lang pack files dir (build_lang_packs.py --files)> \
      --catalog <build_lang_packs.py --dump json> \
      --items <vnum TAB Polish name of player.item_proto> --mobs <vnum TAB Polish name of player.mob_proto>
"""
import argparse
import json
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LANG = os.path.join(HERE, "..", "..", "linux-port", "docker", "game", "lang")
CP = {"cz": 1250, "hu": 1250, "ro": 1250, "gr": 1253, "tr": 1254, "ae": 1256}
BEGIN = "# MT2009_PLUS_TL_FIX_20261120_V1 begin (tools/i18n/fill_server_names.py - the client's names, regenerated)"
END = "# MT2009_PLUS_TL_FIX_20261120_V1 end"
# a Dragon Stone's step (the server's "Najnizszy / Niski / Sredni / Wysoki / Najwyzszy")
DS_STEPS = {"en": ("Lowest", "Low", "Medium", "High", "Highest"),
            "de": ("Niedrigste", "Niedrig", "Mittel", "Hoch", "H\u00f6chste")}
FORBIDDEN = re.compile(r"metin\s*2(?!\d)|gameforge", re.I)


def fold(s):
    s = s.replace("ł", "l").replace("Ł", "L")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def norm(s):
    return re.sub(r"\s+", "", fold(s)).lower()


def read_names(path, cp):
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, "rb").read().decode("cp%d" % cp, "replace").replace("\r", "").split("\n"):
        p = line.split("\t")
        if len(p) >= 2 and p[0].strip().isdigit() and p[1].strip():
            out[int(p[0])] = p[1].strip()
    return out


def read_dump(path):
    out = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        p = line.rstrip("\n").split("\t")
        if len(p) >= 2 and p[0].strip().isdigit():
            out[int(p[0])] = p[1]
    return out


def read_table(path):
    have = set()
    lines = []
    if os.path.exists(path):
        inside = False
        for line in open(path, encoding="utf-8").read().split("\n"):
            if line == BEGIN:
                inside = True
                continue
            if line == END:
                inside = False
                continue
            if inside:
                continue
            lines.append(line)
            p = line.split("\t")
            if len(p) >= 2 and p[0].isdigit():
                have.add(int(p[0]))
    while lines and lines[-1] == "":
        lines.pop()
    return lines, have


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files")
    ap.add_argument("--items", required=True)
    ap.add_argument("--mobs", required=True)
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--lang-dir", default=LANG)
    args = ap.parse_args()
    loc = os.path.join(args.files, "locale")
    langs = sorted(d for d in os.listdir(args.lang_dir) if os.path.isdir(os.path.join(args.lang_dir, d)))
    cat = json.load(open(args.catalog, encoding="utf-8"))
    for kind, dump, ds in (("item", read_dump(args.items), True), ("mob", read_dump(args.mobs), False)):
        # the client's Polish names (its item_proto / mob_proto, the catalog of build_lang_packs.py)
        client_pl = dict((int(k), t) for d, k, t in cat["entries"] if d == kind and k.isdigit())
        en = read_names(os.path.join(loc, "en", kind + "_names.txt"), 1252)
        for code in langs:
            names = read_names(os.path.join(loc, code, kind + "_names.txt"), CP.get(code, 1252))
            if not names:
                continue
            path = os.path.join(args.lang_dir, code, kind + "_names.tsv")
            lines, have = read_table(path)
            add = []
            for v in sorted(dump):
                is_ds = ds and 110000 <= v <= 169999
                base = v // 100 * 100 if is_ds else v
                if v in have or base not in names:
                    continue
                tr = names[base]
                if is_ds and code in DS_STEPS:
                    # the client names a Dragon Stone's grade only (its vnum's hundreds); the server's name its step too
                    tr = "%s (%s)" % (tr, DS_STEPS[code][min(4, (v // 100) % 10)])
                if FORBIDDEN.search(tr) or norm(tr) == norm(dump[v]):
                    continue
                if code != "en" and en.get(v) == tr:
                    continue
                if not is_ds and (v not in client_pl or norm(client_pl[v]) != norm(dump[v])):
                    continue
                if norm(tr) == norm(client_pl.get(v, "")):
                    continue
                add.append("%d\t%s" % (v, tr.replace("\\", "\\\\")))
            out = lines + ([BEGIN] + add + [END] if add else [])
            open(path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
            print("%s %s: +%d" % (code, kind, len(add)))


if __name__ == "__main__":
    main()

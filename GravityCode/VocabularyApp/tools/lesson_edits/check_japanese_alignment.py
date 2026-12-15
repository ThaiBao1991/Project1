"""Find whole Japanese headwords and their conjugated forms in existing course dialogue."""
import argparse
from functools import lru_cache
from collections import Counter
from pathlib import Path
import re

from fugashi import Tagger
from japanese_curriculum import DATA, SLUG, course_db, dump, hira, norm


def matcher():
    tag = Tagger()

    @lru_cache(maxsize=65536)
    def tokens(text):
        rows = []
        for node in tag(re.sub(r"\s+", "", norm(text))):
            f = node.feature
            # The lexeme and its dictionary pronunciation distinguish e.g. 読む and 呼ぶ.
            lemma = f.lemma or f.orthBase or node.surface
            reading = hira(f.kanaBase or node.surface)
            rows.append((node.surface, f.orthBase or node.surface, lemma, reading, f.pos1))
        return tuple(rows)

    def same(a, b):
        if a[0] == b[0]:
            return True
        return a[2:5] == b[2:5] or (a[1] == b[1] and a[3:5] == b[3:5])

    def find(word, lines, *, standalone=False, reading=None):
        head = list(tokens(word))
        if reading and len(head) == 1:
            token = head[0]
            head[0] = (token[0], token[1], token[2], hira(reading), token[4])
        if not head:
            return None
        for turn, line in enumerate(lines, 1):
            parts = tokens(line)
            for i in range(len(parts) - len(head) + 1):
                if all(same(a, b) for a, b in zip(head, parts[i:i + len(head)])):
                    end = i + len(head)
                    if standalone:
                        # のち in the conventional weather forecast phrase 雨のち曇り
                        # is a complete lexical item, although nouns appear on both sides.
                        weather_nochi = (word == "後" and reading and hira(reading) == "のち" and
                                         parts[i][0] == "のち")
                        if (head[0][4] == "名詞" and i and parts[i-1][4] == "名詞" and
                                not weather_nochi):
                            continue
                        if (head[-1][4] == "名詞" and end < len(parts) and
                                parts[end][4] in ("名詞","接尾辞") and not weather_nochi):
                            continue
                        if word in ("しまう","いる","みる","くる","いく") and i and parts[i-1][0] in ("て","で"):
                            continue
                    if head[-1][4] in ("動詞", "形容詞", "助動詞"):
                        while end < len(parts) and (parts[end][4] == "助動詞" or parts[end][0] in ("て", "で")):
                            end += 1
                    return dict(turn=turn, surface="".join(v[0] for v in parts[i:end]))
        return None
    return find


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=DATA / "existing-alignment.json")
    args = ap.parse_args()
    find = matcher()
    out = {}
    for d in course_db._read_course(course_db.course_path(SLUG))["days"]:
        lines = [t["line_target"] for scene in d.get("dialogue", []) for t in scene.get("turns", [])]
        words = [v["word"] for v in d["vocab"]]
        matches = {v["word"]: hit for v in d["vocab"]
                   if (hit := find(v["word"], lines, reading=v.get("pronunciation")))}
        status = ("alphabet" if course_db.alphabet_only(d) else "reviewed" if d.get("editorial_scene")
                  else "matched" if matches else "unmatched")
        out[d["day"]] = dict(status=status, words=len(words), matches=matches)
    dump(args.output, out)
    print(dict(Counter(r["status"] for r in out.values())), flush=True)


if __name__ == "__main__":
    main()

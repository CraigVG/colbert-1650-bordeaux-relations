#!/usr/bin/env python3
"""Independent recount directly from the two v1 cipher-run TSVs (no upstream decoder).
Word boundaries from the word TSVs, checked against all frozen groups.
The published edition's one documented relabel is a separate mode.
"""
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEY = json.loads((ROOT / "key.json").read_text())
TABLE = {s: (cls, e["value"], e["status"]) for cls in ("letters","syllables","words","names")
         for s, e in KEY[cls].items()}
# The six September-specific letter shapes are supported by repeated words and
# inspected image exemplars, but not independently attested in the November gloss.
SEPT_ONLY = {"ph", "h", "oo", "L", "sx", "gs"}
# 53 belongs to the regularly predicted f row but its one September use is its
# sole found attestation. Report sensitivity rather than silently promoting it.
PREDICTED_ONLY = {"53"}
ACCEPT = {"established", "gloss"}

def lines(path):
    return [row.rstrip("\n").split("\t") for row in path.open()
            if row.strip() and not row.startswith("#")]

def groups(path, edition):
    result = {}
    for _, page, line, raw in lines(path):
        loc = f"{page}.{int(line):02}"
        chunks = raw.strip().removesuffix("~").strip().split(" / ")
        for i, group in enumerate([c.strip() for c in chunks if c.strip() != "{..}"], 1):
            toks = group.split()
            if edition and loc == "139.19" and i == 2:
                assert toks == ["44","?g","84","d","x"]
                toks[1] = "gs"
            result[(loc, i)] = toks
    return result

def canon(word):
    word = unicodedata.normalize("NFD", word.lower())
    return "".join(c for c in word if c.isascii() and c.isalpha()).translate(str.maketrans("vjy","uii"))

def word_rows(label, frozen, words, edition):
    groups_by_id = groups(frozen, edition)
    used = Counter()
    output = []
    for loc, span, intended, *rest in lines(words):
        a, *b = map(int, span.split("-"))
        ids = [(loc, i) for i in range(a, (b[0] if b else a)+1)]
        used.update(ids)
        tokens = [t for id in ids for t in groups_by_id[id]]
        if intended == "-":
            assert tokens == ["[del]"]
            continue
        # One continuous *dechagrin* group is explicitly assigned TWO words.
        # Split, do not credit the same whole group to each.
        if (loc, span) == ("138.20", "1"):
            assert tokens == ["47","y","Zz","vz","tt","ob","d","g"]
            tokens = tokens[:1] if intended == "de" else tokens[1:]
        marks, decode, bases = [], [], []
        for token in tokens:
            sign = token.removeprefix("?")
            cls, val, status = TABLE.get(sign, ("missing","","unknown"))
            bases.append(sign)
            if token.startswith("?"):
                marks.append("doubtful:" + sign)
            if not val:
                marks.append("missing:" + sign)
            elif status not in ACCEPT|{"conflict"}:
                marks.append(status + ":" + sign)
            decode.append(val if val else f"[{sign}]")
        raw_decode = "".join(decode)
        if rest and rest[0]:
            marks.append("editor:" + rest[0])
        mechanical = not marks
        # Names are exact nomenclator values, not additional decoded article words.
        name = len(tokens) == 1 and TABLE.get(bases[0],("", "", ""))[0] == "names"
        sense_mismatch = mechanical and not name and canon(raw_decode) != canon(intended)
        if sense_mismatch:
            assert (loc, span, raw_decode, intended) == ("97.19","4","ce","se"), (loc,span,raw_decode,intended)
        conflict = "96" in bases
        predicted = bool(PREDICTED_ONLY.intersection(bases))
        sept = bool(SEPT_ONLY.intersection(bases))
        output.append(dict(document=label, line=loc, groups=span, intended=intended,
            tokens=" ".join(tokens), raw_decode=raw_decode, holes="; ".join(marks),
            mechanical_r3=int(mechanical), no96=int(mechanical and not conflict),
            strict_sense=int(mechanical and not conflict and not sense_mismatch),
            strict_no53=int(mechanical and not conflict and not sense_mismatch and not predicted),
            without_sept_only=int(mechanical and not conflict and not sense_mismatch and not predicted and not sept),
            ce_se_repair=int(sense_mismatch), conflict96=int(conflict), predicted53=int(predicted),
            september_only=int(sept)))
    assert set(used)==set(groups_by_id), (set(used)-set(groups_by_id),set(groups_by_id)-set(used))
    assert {k:v for k,v in used.items() if v!=1} == ({("138.20",1):2} if label=="12sept" else {})
    print(f"{label} {'edition' if edition else 'literal v1'}: {len(groups_by_id)} groups; "
          f"{len(output)} words, including two in continuous dechagrin where present")
    return output

def summarize(rows):
    n=len(rows)
    for col in ("mechanical_r3","no96","strict_sense","strict_no53","without_sept_only"):
        a=sum(r[col] for r in rows)
        print(f"  {col:20s} {a}/{n} ({a/n:.1%})")
    for r in rows:
        if r["mechanical_r3"] and not r["strict_no53"]:
            print(f"  excluded sensitivity {r['document']} {r['line']} {r['groups']} {r['raw_decode']} -> {r['intended']}")


def main():
    expected={'12sept':(82,91),'0809sept':(99,113)}
    import sys
    for tag,(sure,total) in expected.items():
        d=ROOT/tag
        runs=d/'cipher_v1.tsv'
        rows=word_rows(tag,runs,d/'word_divisions.tsv',True)
        assert (sum(r['strict_no53'] for r in rows),len(rows))==(sure,total)
        # Reconstruct literal line-by-line decode, retaining doubtful and conflicting signs.
        raw=[]
        for _,page,line,signs in lines(runs):
            loc=f"{page}.{int(line):02}"
            s=signs
            if loc=='139.19': s=s.replace('?g','gs',1)
            chunks=[]
            for g in s.removesuffix("~").strip().split(" / "):
                if g.strip()=="{..}": chunks.append("{clear}"); continue
                decoded=[]
                for token in g.split():
                    sign=token.removeprefix("?")
                    _,v,st=TABLE.get(sign,("missing","","unknown"))
                    z=v or "["+sign+"]"
                    if token.startswith("?") or st not in ACCEPT or sign=="96":
                        z="[?"+z+"]"
                    decoded.append(z)
                chunks.append("".join(decoded))
            raw.append(f"{loc} CIPHER: {s}\n{loc} DECODE: {' / '.join(chunks)}")
        decryption="\n".join(raw)+"\n"
        result={'sure':sure,'cipher_words':total,'holes':total-sure,'status':'read in part'}
        if '--write' in sys.argv:
            with (d/'words.tsv').open('w',newline='',encoding='utf-8') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
            (d/'decryption.txt').write_text(decryption)
            (d/'count.json').write_text(json.dumps(result,indent=2)+'\n')
        else:
            assert (d/'decryption.txt').read_text()==decryption
            assert json.loads((d/'count.json').read_text())==result
            with (d/'words.tsv').open() as f:
                assert list(csv.DictReader(f,delimiter='\t'))==[{k:str(v) for k,v in r.items()} for r in rows]
        print(f"{tag}: {sure}/{total} ({sure/total:.1%}), read in part")
    print("Combined: 181/204 (88.7%), read in part")
if __name__=="__main__": main()

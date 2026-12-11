"""Rebuild both linked files from the last original PT releases. Run from a Git clone."""

from pathlib import Path
import json, subprocess

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/"
TEMPLATE = "templates/Prokyo-AIO-BR.json"
LANG = json.loads((ROOT / "tools/languages.json").read_bytes())
others = [row for row in LANG if row[0] != "PT"]


def original(name):
    return json.loads(
        subprocess.check_output(["git", "show", "5607f7f:" + name], cwd=ROOT)
    )


def save(name, obj):
    text = json.dumps(obj, ensure_ascii=False, indent=2)
    if name == TEMPLATE:
        # Keep each expression on a separate line, without redundant indentation of generated cases.
        text = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace(
            "},{", "},\n{"
        )
    (ROOT / name).write_text(text + "\n", encoding="utf8", newline="\n")


def value(code, name, iso, regions, native):
    # A Select option carries all exact aliases. This is also the 'lang=' filter syntax.
    return "PT" if code == "PT" else unique(code, iso, regions, name, native)


def switch(pt, fn):
    return {
        "__switch": "inputs.language",
        "cases": {value(*r): fn(*r) for r in others},
        "default": pt,
    }


# ISO codes are the first two characters of every option. The separator is
# present only for international profiles. PT and missing inputs use the original.
ISO = "{{inputs.language.0}}{{inputs.language.1}}"


def branch(pt, other):
    return {"__switch": "inputs.language.2", "cases": {"|": other}, "default": pt}


def rule(label, expr, score=0):
    return dict(expression=f"/* {label} */ {expr}", score=score, enabled=True)


def unique(*parts):
    return "|".join(dict.fromkeys("|".join(parts).split("|")))


def patterns(code, name, iso, regions, native):
    # Short codes need a track context. Do not turn words like IT, NO, HI or MAY into language claims.
    long = unique(name, native)
    if code == "PA":
        long += "|panjabi"
    if code == "FR":
        long += "|TRUEFRENCH|VFF|VFQ|VFI"
    if code == "ES":
        long += "|LATAM"
    atom = unique(long, regions, iso, code).replace(" ", r"[ ._-]+")
    sep = r"[\s._:=+-]+"
    start = r"(?:^|[ ._+:\[\(\-])"
    end = r"(?=$|[ ._+:\]\)\-])"

    def pat(title, body):
        return dict(name=code + " " + title, pattern="/" + body + "/i", score=0)

    def declared(title, kind, opposite):
        # Audio.EN.Subs.PT vs PT.Audio.EN.Subs. A terminal field label
        # belongs to the code before it. A leading label owns the next code.
        token = "(?:" + atom + ")"
        terminal = r"(?=$|[ ._-](?:mkv|mp4|avi|web|x26[45]|[0-9]{3,4}p)\b)"
        first = f"{kind}{sep}{token}(?!{sep}{opposite}{terminal})"
        last = rf"(?:(?<!\b{opposite}[ ._:=+-]){token}{sep}{kind}|{token}{sep}{kind}{terminal})"
        direct = f"{start}(?:{first}|{last}){end}"
        block = rf"\[{kind}{sep}(?:[^\[\]\r\n]*?[\s,._+/-])?{token}(?=[\s,._+/\]-])"
        return pat(title, direct + "|" + block)

    audio = r"(?:audio|áudio|dub(?:bed|bing)?|dual[ ._-]?audio|dublad[oa])"
    subtitle = r"(?:subs?|subtitles?|legendas?|legendad[oa]|srt|cc)"
    return [
        declared("Audio declarado", audio, subtitle),
        declared("Legenda declarada", subtitle, audio),
        pat("Marcador", start + "(?:" + long.replace(" ", r"[ ._-]+") + ")" + end),
    ]


def rules(code, name, iso, regions, native):
    # Titles without a language tag need full names for substring matches.
    # Keep these tests separate so short ISO codes never match inside words.
    helpers = []
    common = []
    names = unique(name, native)
    malay = code == "MS"

    # Match all constraints on ONE track. Title is only a fallback for absent language.
    def tracks(sub=False, tags="", channels="", flags=True):
        fn = "subtitleTrack" if sub else "audioTrack"
        tests = []
        if tags:
            tests.append("tags=" + tags)
        if channels:
            tests.append("channels=" + channels)
        if flags:
            tests += (
                ["!forced", "!title~forced|forçad|forcad|comment|coment"]
                if sub
                else [
                    "!commentary",
                    "!visualImpaired",
                    "!title~comment|coment|audiodes|audio des|audio-des|descriptive|described",
                ]
            )

        def one(*conditions):
            return fn + "(streams,'" + "','".join([*conditions, *tests]) + "')"

        avoid = ["!title~Malayalam"] if malay else []
        title = one("!lang", "title~" + names, *avoid)
        marker = (
            "Título "
            + (tags or ("legenda" if sub else "áudio"))
            + (" " + channels if channels else "")
            + (" bruto" if not flags else "")
        )
        helpers.append(rule(marker, title))
        aliases = "{{inputs.language}}"
        return (
            "merge("
            + ",".join(
                [
                    one("lang=" + aliases),
                    one("!lang", "title=" + aliases),
                    matched(marker),
                ]
            )
            + ")"
        )

    def matched(*labels):
        return "rseMatched(streams,'" + "','".join(labels) + "')"

    def rg(label):
        return f"regexMatched(streams,'{code} {label}')"

    def meta(fn):
        vals = [name]
        if code == "ES":
            vals += ["Latino"]
        if code == "PA":
            vals += ["Panjabi", "pa", "pan"]
        marker = "Metadados " + fn
        helpers.append(rule(marker, fn + "(streams,'" + "','".join(vals) + "')"))
        return matched(marker)

    subtitle_hint = meta("subtitle")
    audio_hint = meta("language")
    code = ISO
    ad, sd, mark = map(rg, ["Audio declarado", "Legenda declarada", "Marcador"])
    sub = f"Legenda {code} confirmada"
    aud = f"Audio {code} confirmado"
    # Explicit track information outranks filename hints. No generic dub, DUAL or country/group inference.
    items = [
        rule(sub, tracks(True)),
        rule(
            f"Legenda {code} indicada",
            f"negate(merge(regexMatched(streams,'Legenda restrita'),subtitleTrack(streams,'lang'),{tracks(True,flags=False)}),merge({sd},{subtitle_hint},negate({ad},regexMatched({mark},'Contexto legenda'))))",
        ),
        rule(aud, tracks()),
        rule(
            f"Audio {code} indicado",
            f"negate(merge(regexMatched(streams,'Audio restrito'),audioTrack(streams,'lang'),{tracks(flags=False)},negate(audioTrack(streams),mediaInfoQuality(streams,'probe'))),"
            f"merge({ad},keyword(streams,'indexer','audio {code} declarado'),negate(merge({sd},{subtitle_hint},{matched(sub)},regexMatched(streams,'Contexto legenda')),merge({audio_hint},{mark}))))",
        ),
    ]
    formats = ["Atmos", "DTS:X", "TrueHD", "DTS-HD MA", "DD+"]
    labels = [f"Faixa {code} {f}" for f in formats]
    common += [rule(l, tracks(tags=f)) for l, f in zip(labels, formats)]
    for ch in ["7.1", "5.1"]:
        label = f"Canais {code} {ch}"
        terms = []
        for i, tag in enumerate(formats + [""]):
            term = tracks(tags=tag, channels=ch)
            if i:
                term = f"negate({matched(*labels[:i])},{term})"
            terms.append(term)
        # Keep expressions below AIOStreams' default 3000 character limit.
        for i in range(0, 6, 2):
            previous = [matched(label + " aux " + str(i // 2))] if i else []
            title = label if i == 4 else label + " aux " + str(i // 2 + 1)
            common.append(
                rule(title, "merge(" + ",".join(previous + terms[i : i + 2]) + ")")
            )
    # Original quality weights, scoped to the selected language.
    lossless = f"Lossless {code}"
    multi = f"Multicanal {code}"
    common.extend(
        [
            rule(lossless, tracks(tags="TrueHD|DTS-HD MA|DTS:X|FLAC|PCM"), 800),
            rule(
                multi,
                f"negate({matched(lossless)},{tracks(tags='DD+|DTS-HD|DTS|DTS-ES')})",
                400,
            ),
            rule(
                f"Com perdas {code}",
                f"negate({matched(lossless,multi)},{tracks(tags='AAC|OPUS|DD')})",
                200,
            ),
            rule(f"Atmos {code} - desempate", matched(labels[0]), 150),
        ]
    )
    return helpers, items + common


t = original(TEMPLATE)
c = t["config"]
m = t["metadata"]
m.update(
    version="1.1.0",
    description="Escolha um dos 46 idiomas para priorizar áudio e legendas. PT-BR mantém o perfil original. / Choose one of 46 languages for audio and subtitle priority. Pair with Prokyo | Cinema Badges.",
    changelogUrl=RAW + "templates/CHANGELOG.md",
    inputs=[
        dict(
            id="language",
            type="select",
            required=True,
            default="PT",
            name="Idioma de áudio e legendas / Audio and subtitle language",
            description="Áudio primeiro, depois legendas e demais versões. / Audio first, then subtitles and other versions. Use the latest Prokyo | Cinema Badges.",
            options=[
                dict(
                    value=value(x, n, iso, reg, v),
                    label=f'{n} · {v.split("|")[0]}' if n != v.split("|")[0] else n,
                )
                for x, n, iso, reg, v in LANG
            ],
        )
    ],
)


# A missing value also falls back to the original PT configuration.
def br_only(obj):
    return dict(obj, __if="!inputs.language or inputs.language == PT")


c["addonName"] = switch(c["addonName"], lambda k, *_: "AIO " + k + " Quality")
c["addonDescription"] = switch(
    c["addonDescription"], lambda k, n, *_: f"{n} audio and subtitle priority • Prokyo"
)
assert c["presets"][-1]["options"]["name"] == "FenixFlix"
c["presets"][-1] = br_only(c["presets"][-1])
assert all(x["addonName"] == "FenixFlix" for x in c["catalogModifications"])
c["catalogModifications"] = [br_only(x) for x in c["catalogModifications"]]
rx = c["rankedRegexPatterns"]
c["rankedRegexPatterns"] = [
    *map(br_only, rx[:15]),
    *(
        dict(p, __if="inputs.language == " + value(*row))
        for row in others
        for p in patterns(*row)
    ),
    dict(
        __if="inputs.language and inputs.language != PT",
        **dict(
            name="Contexto legenda",
            pattern=r"/\b(?:subs?|subtitles?|legendas?|legendad[oa]|multi[ ._-]*subs?|srt|forced|forçad[oa])\b/i",
            score=0,
        ),
    ),
    dict(
        __if="inputs.language and inputs.language != PT",
        name="Legenda restrita",
        pattern=r"/\b(?:forced|forçad[oa]s?|forcad[oa]s?|signs[ ._-]*only|commentary)\b/i",
        score=0,
    ),
    dict(
        __if="inputs.language and inputs.language != PT",
        name="Audio restrito",
        pattern=r"/\b(?:commentary|commentaries|descriptive[ ._-]*audio|audio[ ._-]*description)\b/i",
        score=0,
    ),
    rx[15],
    br_only(rx[16]),
]
r = c["rankedStreamExpressions"]
assert (
    "Audio lossless" in r[147]["expression"]
    and "Bad Dual" in r[152]["expression"]
    and "Legenda PT confirmada" in r[173]["expression"]
)
blocks = {value(*row): rules(*row) for row in others}
shared = next(iter(blocks.values()))[1]
assert all(common == shared for _, common in blocks.values())
international = {"__if": "inputs.language and inputs.language != PT", "__value": shared}
c["rankedStreamExpressions"] = [
    *r[:147],
    *map(br_only, r[147:151]),
    r[151],
    br_only(r[152]),
    *r[153:173],
    switch(r[173:194], lambda *row: blocks[value(*row)][0]),
    international,
    *r[194:],
]
p = c["preferredStreamExpressions"]
c["preferredStreamExpressions"] = [
    branch(
        p[:4],
        [
            dict(x, expression=x["expression"].replace(" PT ", f" {ISO} "))
            for x in p[:4]
        ],
    ),
    *p[4:],
]
d = c["dynamicAddonFetching"]
d["condition"] = branch(d["condition"], d["condition"].replace(" PT ", f" {ISO} "))
save(TEMPLATE, t)

pack = original("badges.json")
b = pack["badges"]
new = []
for code, name, *_ in others:
    for i, (kind, file) in enumerate([("Audio", "audio"), ("Subtitles", "subs")]):
        new.append(
            dict(
                b[i],
                label=f"{kind} · {name}",
                match=b[i]["match"].replace(" PT ", f" {code} "),
                image=RAW + f"languages/{file}-{code.lower()}.png",
            )
        )
allcodes = "(?:" + "|".join(x[0] for x in LANG) + ")"
for badge in b[49:56]:
    assert " PT " in badge["match"]
    badge["match"] = badge["match"].replace(" PT ", " " + allcodes + " ")
pack["badges"] = b[:2] + new + b[2:]
save("badges.json", pack)
print("bytes", (ROOT / TEMPLATE).stat().st_size, "badges", len(pack["badges"]))

"""電車と鹿のせいで遅刻した言い訳を一行で仕立てる記録。

遅刻の言い訳で一番笑えるのは、大きな嘘ではなく
「写真を撮り直すために電車が止まる」という、
あり得ないのに絵が浮かぶ小さな出来事である。
鹿が瞬きしたせいで撮り直しになった、という
一段の無駄が、遅れた側の焦りと運転士の
のんきさの対比を一行の中に閉じ込める。
上司にそのまま声に出して言える短さと、
聞いた人が思わず映像を思い浮かべる順序を
意識し、プログラムは一行であることと
160文字以内であることを確かめてから書き出す。
この再著者化では、開始後に改めて同じ筋立てを
自分の言葉で書き直し、検証の順序も整え直した。
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my train stopped for a deer on the tracks, the driver got out for a photo, and the deer blinked, so we had to retake it twice."


def excuse_scene_anchor(text: str) -> str:
    """Return the everyday scene the excuse quietly leans on.

    The brief rewards an excuse that sounds ridiculous yet
    visual, so the helper checks that the line anchors the
    lateness in a commuter train stopped on the tracks
    rather than in a vague claim about traffic, and labels
    the line accordingly for later checks.
    """
    lowered = text.lower()
    if "train" in lowered and "deer" in lowered:
        return "train-deer-photo"
    return "other"


def excuse_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the line's shape.

    The signature mixes the scene-anchor label with the
    total character length, so a draft that changes either
    the culprit or the wording produces a new label.
    """
    return f"late-{excuse_scene_anchor(text)}-{len(text)}c"


def retake_count(text: str = ENTRY) -> int:
    """Return how many retakes the line blames for the delay.

    The joke turns on one small wasted moment being
    repeated, so the helper reads the closing word of
    the line and reports the retake count it implies.
    """
    if text.rstrip(".").endswith("twice"):
        return 2
    return 0


def manager_ready(text: str = ENTRY) -> bool:
    """Return True when the line can be said aloud to a manager.

    A late excuse only lands if it can be delivered in one
    breath, in a meeting doorway, without any setup. The
    check keeps the line within the 160 character cap the
    bounty sets and confirms it opens with the apology
    itself, so the speaker can say it exactly as written.
    """
    return text.startswith("Sorry") and len(text) <= 160


def believability_note() -> str:
    """Return a short note on why the excuse almost works.

    Trains really do stop for animals on the tracks, and
    everyone has retaken a photo because somebody blinked.
    Moving that familiar retake into the driver's cab is
    the only invention, which keeps the lateness feeling
    oddly plausible while the picture stays absurd.
    """
    return "The retake is real; only the photographer is new."


def main() -> None:
    # Verify the single-line shape and the train-and-deer anchor.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Sorry I'm late")
    assert excuse_scene_anchor(ENTRY) == "train-deer-photo"
    assert manager_ready()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    assert retake_count() == 2
    # The retake count is the punchline, so it is checked after writing.
    print(f"wrote {output} ({len(ENTRY)} chars, {excuse_signature()})")
    print(believability_note())


if __name__ == "__main__":
    main()

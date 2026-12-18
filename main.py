"""遅刻の言い訳を、電車と鹿と撮り直しで組み立てる一行もの。

面白い言い訳の条件は、突拍子のなさよりも絵の浮かびやすさだ。
線路に鹿が出て電車が止まる。ここまでは現実にも起こりうる。
そこへ運転士が写真を撮り、鹿の瞬きで撮り直しになるという
小さな寄り道を足すと、遅れた人間の焦りだけが取り残される。
その取り残され感こそが笑いの中心で、上司の前で一息に
言い切れる長さに収めることが、この一行の設計条件である。
書き出しの前に、文字数と一行形式と謝罪の出だしを点検する。
"""

from pathlib import Path

ENTRY = "Sorry I'm late — my train stopped for a deer on the tracks, the driver got out for a photo, and the deer blinked, so we had to retake it twice."


def scene_tag(text: str) -> str:
    """Which everyday scene the excuse is built on, as a tag.

    A vague traffic claim would not be funny, so this tagger
    confirms the lateness is pinned to a train halted by a
    deer, and returns a label the rest of the program uses
    when it describes the entry.
    """
    low = text.lower()
    if "deer" in low and "train" in low:
        return "deer-halts-train"
    return "unanchored"


def entry_label(text: str = ENTRY) -> str:
    """A compact label describing this exact wording.

    Joining the scene tag with the character count means any
    edit to the culprit or the phrasing yields a fresh label,
    which makes draft mix-ups easy to spot in the output.
    """
    return f"excuse/{scene_tag(text)}/{len(text)}"


def blamed_retakes(text: str = ENTRY) -> int:
    """How many photo retakes the excuse blames for the delay.

    The comedy lives in the repetition: one retake is an
    accident, two is a photo session. Reading the final word
    of the line tells us which of those the excuse claims.
    """
    if text.rstrip(".").endswith("twice"):
        return 2
    return 0


def doorway_ready(text: str = ENTRY) -> bool:
    """Whether the line works spoken at an office doorway.

    It has to open with the apology itself, stay inside the
    160 character ceiling the bounty imposes, and need no
    preamble, otherwise the moment for saying it has passed.
    """
    return text.startswith("Sorry") and len(text) <= 160


def plausibility_line() -> str:
    """Why the excuse sounds almost, but not quite, believable.

    Animals on tracks genuinely stop trains, and blinked
    photos genuinely get retaken. Only the driver stepping
    out to take the picture is invented, and that single
    invention carries the whole joke.
    """
    return "Everything is true except the photographer's job title."


def main() -> None:
    # Shape checks come first: one line, capped length, apology first.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Sorry I'm late")
    assert scene_tag(ENTRY) == "deer-halts-train"
    assert doorway_ready()
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    assert blamed_retakes() == 2
    # Two retakes, not one, is what turns a delay into a story.
    print(f"saved {target} ({len(ENTRY)} chars, {entry_label()})")
    print(plausibility_line())


if __name__ == "__main__":
    main()

"""Screen-specific, offline checks. Coordinates refer to the native screenshot."""
import base64
import re
import unicodedata


def similar(old, new, point=None, strict=False):
    if (old["width"], old["height"]) != (new["width"], new["height"]):
        return False
    a, b = (base64.b64decode(s["pixels"]) for s in (old, new))
    if len(a) != 96 * 54 or len(b) != len(a):
        return False
    changes = [abs(i - j) for i, j in zip(a, b)]
    # Ignore small animation and glow changes. Recheck the button area separately.
    # Boss selection has moving red streaks behind static controls. Allow diffuse
    # background motion, but reject a new panel or a changed control at the tap.
    if sum(changes) > len(a) * (1.5 if strict else 9):
        return False
    if sum(v > 20 for v in changes) > (25 if strict else 1050):
        return False
    if sum(v > 65 for v in changes) > 32:
        return False
    if point:
        x = point[0] * 96 // old["width"]
        y = point[1] * 54 // old["height"]
        patch = [changes[j * 96 + i] for j in range(max(0, y-2), min(54, y+3))
                 for i in range(max(0, x-4), min(96, x+5))]
        if not patch or sum(patch) > len(patch) * (3 if strict else 11):
            return False
    return True


def clean(text):
    return "".join(unicodedata.normalize("NFKC", text).upper().split())


def label(words, names, x, y, dx=65, dy=32, minimum=0.5):
    hits = [(w["x"], w["y"]) for w in words if clean(w["text"]) in names
            and w["score"] >= minimum and abs(w["x"]-x) <= dx and abs(w["y"]-y) <= dy]
    return hits[0] if len(hits) == 1 else None


def loading(words):
    return any(re.match(r"^(NOW)?(LOADING|CONNECTING|DOWNLOADING|通信中|読み込み中)", clean(w["text"]))
               for w in words)


def prompt(words):
    return any(re.search(r"BATTLECLEAR|FAILED|敗北|ステージクリア|REWARD|報酬|TAPTONEXT|"
                         r"スキップ|SKIP|次へ|リトライ|エラー|通信失敗|接続失敗|確認|選択|OK$",
                         clean(w["text"])) for w in words)


def blocked(words):
    return loading(words) or not words or any(
        re.search(r"確認|警告|消費|消失|ダイヤ|購入|実行|リトライ|再出撃|出撃|補充|回復|"
                  r"戦闘開始|キャンセル|よろしい|エラー|^納品$|^受注$|^挑戦$|^AP\d",
                  clean(w["text"])) for w in words)


def advance(words, mode, unit=None):
    """Match only a specific, expected non-spending screen. Never accept arbitrary OK."""
    if blocked(words):
        return None
    if mode == "dialog":
        skip = label(words, {"スキップ", "SKIP"}, 1770, 70, minimum=0.8)
        home = label(words, {"ホーム"}, 196, 1035)
        speaker = any(400 < w["x"] < 1000 and 720 < w["y"] < 780 for w in words)
        speech = any(400 < w["x"] < 1500 and 800 < w["y"] < 910 for w in words)
        if skip and home and speaker and speech:
            return "dialog", skip
    if mode in ("dialog", "complete"):
        for title in ("報告完了", "納品完了", "受注完了"):
            if (label(words, {title}, 960, 382) and
                    label(words, {"リクエストRANK"}, 810, 625, 180, 50, 0.29)):
                return title, (960, 850)
    if mode == "receipt":
        ok = label(words, {"OK"}, 960, 995)
        if (ok and label(words, {"受取結果"}, 960, 94, minimum=0.29)
                and any("報酬を受け取りました" in w["text"] for w in words)):
            return "receipt", ok
    if mode == "next" and unit:
        button = label(words, {"TAPTONEXT"}, 960, 1025)
        if button and label(words, {clean(unit)}, 960, 948, 150, 35):
            return "next", button
    return None


def materials(words):
    """Return selected/available for the rightmost R material, without confirming LV up."""
    if (not label(words, {"LVアップ"}, 960, 94)
            or not label(words, {"キャンセル"}, 770, 995)
            or not label(words, {"LVアップ"}, 1150, 995)
            or not any("LVアップ素材を使用" in clean(w["text"]) for w in words)):
        return None
    counts = []
    for x in (580, 770, 960):
        found = [clean(w["text"]) for w in words if abs(w["x"]-x) < 60
                 and abs(w["y"]-400) < 25 and w["score"] >= 0.5]
        if len(found) != 1 or not re.fullmatch(r"\d+/\d+", found[0]):
            return None
        counts.append(tuple(map(int, found[0].split("/"))))
    if counts[0][0] or counts[1][0]:
        return None
    return counts[2]

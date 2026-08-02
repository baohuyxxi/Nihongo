#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Hiragana Trainer - Terminal version
Features:
 - Study mode: show full table with romaji and Vietnamese-friendly reading
 - Quiz mode: show random hiragana, you type reading (romaji-like). Accepts small variants.
 - Multiple-choice mode: choose 1/4
 - Review wrong answers at the end
 - Simple score tracking
"""

import random
import sys

# Map hiragana -> canonical romaji and approximate Vietnamese reading (string)
HIRAGANA = {
    "あ": ("a", "a"),    "い": ("i", "i"),    "う": ("u", "u"),    "え": ("e", "ê"),   "お": ("o", "o"),
    "か": ("ka", "ka"),  "き": ("ki", "ki"),  "く": ("ku", "ku"),  "け": ("ke", "ke"), "こ": ("ko", "ko"),
    "さ": ("sa", "sa"),  "し": ("shi", "shi"),"す": ("su", "su"),  "せ": ("se", "se"), "そ": ("so", "so"),
    "た": ("ta", "ta"),  "ち": ("chi", "chi"),"つ": ("tsu","tsu"), "て": ("te", "te"), "と": ("to", "to"),
    "な": ("na", "na"),  "に": ("ni", "ni"),  "ぬ": ("nu", "nu"),  "ね": ("ne", "ne"), "の": ("no", "no"),
    "は": ("ha", "ha"),  "ひ": ("hi", "hi"),  "ふ": ("fu", "fu"),  "へ": ("he", "he"), "ほ": ("ho", "ho"),
    "ま": ("ma", "ma"),  "み": ("mi", "mi"),  "む": ("mu", "mu"),  "め": ("me", "me"), "も": ("mo", "mo"),
    "や": ("ya", "ya"),                    "ゆ": ("yu", "yu"),                   "よ": ("yo", "yo"),
    "ら": ("ra", "ra"),  "り": ("ri", "ri"),  "る": ("ru", "ru"),  "れ": ("re", "re"), "ろ": ("ro", "ro"),
    "わ": ("wa", "wa"),                                        "を": ("wo", "wo"),
    "ん": ("n", "n"),
    # voiced
    "が": ("ga", "ga"), "ぎ": ("gi", "gi"), "ぐ": ("gu", "gu"), "げ": ("ge", "ge"), "ご": ("go", "go"),
    "ざ": ("za", "za"), "じ": ("ji", "ji"), "ず": ("zu", "zu"), "ぜ": ("ze", "ze"), "ぞ": ("zo", "zo"),
    "だ": ("da", "da"), "ぢ": ("ji", "ji"), "づ": ("zu", "zu"), "で": ("de", "de"), "ど": ("do", "do"),
    "ば": ("ba", "ba"), "び": ("bi", "bi"), "ぶ": ("bu", "bu"), "べ": ("be", "be"), "ぼ": ("bo", "bo"),
    "ぱ": ("pa", "pa"), "ぴ": ("pi", "pi"), "ぷ": ("pu", "pu"), "ぺ": ("pe", "pe"), "ぽ": ("po", "po"),
    # combinations (basic small ya yu yo)
    "きゃ": ("kya", "kya"), "きゅ": ("kyu", "kyu"), "きょ": ("kyo", "kyo"),
    "しゃ": ("sha", "sha"), "しゅ": ("shu", "shu"), "しょ": ("sho", "sho"),
    "ちゃ": ("cha", "cha"), "ちゅ": ("chu", "chu"), "ちょ": ("cho", "cho"),
    "にゃ": ("nya", "nya"), "にゅ": ("nyu", "nyu"), "にょ": ("nyo", "nyo"),
    "ひゃ": ("hya", "hya"), "ひゅ": ("hyu", "hyu"), "ひょ": ("hyo", "hyo"),
    "みゃ": ("mya", "mya"), "みゅ": ("myu", "myu"), "みょ": ("myo", "myo"),
    "りゃ": ("rya", "rya"), "りゅ": ("ryu", "ryu"), "りょ": ("ryo", "ryo"),
    "ぎゃ": ("gya", "gya"), "ぎゅ": ("gyu", "gyu"), "ぎょ": ("gyo", "gyo"),
    "じゃ": ("ja", "ja"),   "じゅ": ("ju", "ju"),   "じょ": ("jo", "jo"),
    "びゃ": ("bya", "bya"), "びゅ": ("byu", "byu"), "びょ": ("byo", "byo"),
    "ぴゃ": ("pya", "pya"), "ぴゅ": ("pyu", "pyu"), "ぴょ": ("pyo", "pyo"),
}

# Accept some common input variants for romaji:
VARIANTS = {
    "shi": {"shi", "si"},
    "chi": {"chi", "ti"},
    "tsu": {"tsu", "tu"},
    "fu": {"fu", "hu"},
    "ji": {"ji", "zi"},
    "ja": {"ja", "zya", "jya"},
    "ju": {"ju", "zyu", "jyu"},
    "jo": {"jo", "zyo", "jyo"},
    "wo": {"wo", "o"},
    # n sometimes typed as 'nn'
    "n": {"n", "nn"}
}
# Expand variants map to lookup: variant->canonical
VARIANT_TO_CANON = {}
for canon, variants in VARIANTS.items():
    for v in variants:
        VARIANT_TO_CANON[v] = canon

def normalize_answer(ans: str) -> str:
    """Lowercase, strip, convert some common variants to canonical romaji."""
    s = ans.strip().lower()
    # map variant forms
    if s in VARIANT_TO_CANON:
        return VARIANT_TO_CANON[s]
    # also allow 'ca' for 'ka' (vietnamese habit)
    if s == "ca": return "ka"
    if s == "xa": return "sa"
    if s == "di": return "ji"
    return s

def is_correct(given: str, correct_romaji: str) -> bool:
    g = normalize_answer(given)
    c = normalize_answer(correct_romaji)
    # accept exact or known variants
    if g == c:
        return True
    # check variant mapping both ways
    if g in VARIANT_TO_CANON and VARIANT_TO_CANON[g] == c: return True
    if c in VARIANT_TO_CANON and VARIANT_TO_CANON[c] == g: return True
    return False

def choose_mode():
    print("Chọn chế độ:")
    print("  1) Study - xem bảng Hiragana")
    print("  2) Quiz - nhập cách đọc (gõ romaji / tiếng Việt gần giống)")
    print("  3) Multiple choice - chọn 1 trong 4")
    print("  4) Exit")
    while True:
        c = input("Chọn (1-4): ").strip()
        if c in {"1","2","3","4"}:
            return c
        print("Hãy nhập 1, 2, 3 hoặc 4.")

def study_mode():
    print("\n=== Study mode: bảng Hiragana (chữ -> romaji -> đọc gần VN) ===\n")
    items = sorted(HIRAGANA.items(), key=lambda x: x[0])
    # Print in columns
    for i, (kana, (romaji, vn)) in enumerate(items, 1):
        print(f"{kana:3}  {romaji:6}  ({vn})", end="")
        if i % 4 == 0:
            print()
        else:
            print("   ", end="")
    print("\n\nMột vài biến thể được chấp nhận: si=shi, ti=chi, tu=tsu, hu=fu, zi=ji, nn=n, ca=ka\n")

def quiz_mode(n_questions=20):
    keys = list(HIRAGANA.keys())
    wrong = []
    correct = 0
    print(f"\n=== Quiz mode: bạn sẽ được hỏi {n_questions} câu ===")
    for i in range(1, n_questions+1):
        kana = random.choice(keys)
        romaji, vn = HIRAGANA[kana]
        answer = input(f"{i}. Cách đọc của '{kana}' ? ").strip()
        if is_correct(answer, romaji):
            print(" -> Đúng!")
            correct += 1
        else:
            print(f" -> Sai. Đúng là: {romaji} ({vn})")
            wrong.append((kana, romaji, vn, answer))
    print(f"\nKết quả: {correct}/{n_questions} đúng.")
    if wrong:
        print("\nNhững câu sai (kana - đúng - bạn đã nhập):")
        for k, r, v, a in wrong:
            print(f"  {k}  - {r} ({v})  - bạn: '{a}'")
    print()

def multiple_choice_mode(n_questions=15):
    keys = list(HIRAGANA.keys())
    wrong = []
    correct = 0
    print(f"\n=== Multiple choice: {n_questions} câu ===")
    for i in range(1, n_questions+1):
        kana = random.choice(keys)
        correct_romaji, vn = HIRAGANA[kana]
        # build options
        opts = {correct_romaji}
        while len(opts) < 4:
            other = random.choice(keys)
            opts.add(HIRAGANA[other][0])
        opts = list(opts)
        random.shuffle(opts)
        # show choices
        print(f"{i}. '{kana}' ->")
        for idx, o in enumerate(opts, 1):
            print(f"   {idx}) {o}")
        choice = input("Chọn (1-4): ").strip()
        if not choice.isdigit() or not (1 <= int(choice) <= 4):
            print("Nhập không hợp lệ, tính là sai.")
            selected = ""
        else:
            selected = opts[int(choice)-1]
        if selected and is_correct(selected, correct_romaji):
            print(" -> Đúng!")
            correct += 1
        else:
            print(f" -> Sai. Đúng là: {correct_romaji} ({vn})")
            wrong.append((kana, correct_romaji, vn))
    print(f"\nKết quả: {correct}/{n_questions} đúng.")
    if wrong:
        print("\nNhững câu sai:")
        for k, r, v in wrong:
            print(f"  {k}  - {r} ({v})")
    print()

def main():
    print("Chào! Đây là Hiragana Trainer (terminal).")
    while True:
        c = choose_mode()
        if c == "1":
            study_mode()
        elif c == "2":
            try:
                n = int(input("Muốn làm bao nhiêu câu? (mặc định 20): ") or "20")
            except:
                n = 20
            quiz_mode(n_questions=n)
        elif c == "3":
            try:
                n = int(input("Muốn làm bao nhiêu câu? (mặc định 15): ") or "15")
            except:
                n = 15
            multiple_choice_mode(n_questions=n)
        else:
            print("Tạm biệt! Chúc bạn học tốt.")
            break
        # after each round offer to continue or exit
        cont = input("Bạn có muốn tiếp tục? (y/n): ").strip().lower()
        if cont not in {"y", "yes", "đ", "d"}:
            print("Kết thúc. Hẹn gặp lại!")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nĐã thoát. Tạm biệt!")
        sys.exit(0)

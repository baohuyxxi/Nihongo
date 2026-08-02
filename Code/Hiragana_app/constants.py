import os

BASE_DIR = os.path.dirname(__file__)

AUDIO_DIR = os.path.join(BASE_DIR, "assets", "audio")
GIF_DIR   = os.path.join(BASE_DIR, "assets", "gifs")

# ==========================
# HIRAGANA WITH TYPE GROUPS
# ==========================

HIRAGANA_TABLE = {
    # ---- 46 âm gốc ----
    "あ": {"romaji": "a", "type": "core"},
    "い": {"romaji": "i", "type": "core"},
    "う": {"romaji": "u", "type": "core"},
    "え": {"romaji": "e", "type": "core"},
    "お": {"romaji": "o", "type": "core"},

    "か": {"romaji": "ka", "type": "core"},
    "き": {"romaji": "ki", "type": "core"},
    "く": {"romaji": "ku", "type": "core"},
    "け": {"romaji": "ke", "type": "core"},
    "こ": {"romaji": "ko", "type": "core"},

    "さ": {"romaji": "sa", "type": "core"},
    "し": {"romaji": "shi", "type": "core"},
    "す": {"romaji": "su", "type": "core"},
    "せ": {"romaji": "se", "type": "core"},
    "そ": {"romaji": "so", "type": "core"},

    "た": {"romaji": "ta", "type": "core"},
    "ち": {"romaji": "chi", "type": "core"},
    "つ": {"romaji": "tsu", "type": "core"},
    "て": {"romaji": "te", "type": "core"},
    "と": {"romaji": "to", "type": "core"},

    "な": {"romaji": "na", "type": "core"},
    "に": {"romaji": "ni", "type": "core"},
    "ぬ": {"romaji": "nu", "type": "core"},
    "ね": {"romaji": "ne", "type": "core"},
    "の": {"romaji": "no", "type": "core"},

    "は": {"romaji": "ha", "type": "core"},
    "ひ": {"romaji": "hi", "type": "core"},
    "ふ": {"romaji": "fu", "type": "core"},
    "へ": {"romaji": "he", "type": "core"},
    "ほ": {"romaji": "ho", "type": "core"},

    "ま": {"romaji": "ma", "type": "core"},
    "み": {"romaji": "mi", "type": "core"},
    "む": {"romaji": "mu", "type": "core"},
    "め": {"romaji": "me", "type": "core"},
    "も": {"romaji": "mo", "type": "core"},

    "や": {"romaji": "ya", "type": "core"},
    "ゆ": {"romaji": "yu", "type": "core"},
    "よ": {"romaji": "yo", "type": "core"},

    "ら": {"romaji": "ra", "type": "core"},
    "り": {"romaji": "ri", "type": "core"},
    "る": {"romaji": "ru", "type": "core"},
    "れ": {"romaji": "re", "type": "core"},
    "ろ": {"romaji": "ro", "type": "core"},

    "わ": {"romaji": "wa", "type": "core"},
    "を": {"romaji": "wo", "type": "core"},
    "ん": {"romaji": "n", "type": "core"},

    # ---- Biến âm (Dakuon) ----
    "が": {"romaji": "ga", "type": "dakuon"},
    "ぎ": {"romaji": "gi", "type": "dakuon"},
    "ぐ": {"romaji": "gu", "type": "dakuon"},
    "げ": {"romaji": "ge", "type": "dakuon"},
    "ご": {"romaji": "go", "type": "dakuon"},

    "ざ": {"romaji": "za", "type": "dakuon"},
    "じ": {"romaji": "ji", "type": "dakuon"},
    "ず": {"romaji": "zu", "type": "dakuon"},
    "ぜ": {"romaji": "ze", "type": "dakuon"},
    "ぞ": {"romaji": "zo", "type": "dakuon"},

    "だ": {"romaji": "da", "type": "dakuon"},
    "ぢ": {"romaji": "ji", "type": "dakuon"},
    "づ": {"romaji": "zu", "type": "dakuon"},
    "で": {"romaji": "de", "type": "dakuon"},
    "ど": {"romaji": "do", "type": "dakuon"},

    "ば": {"romaji": "ba", "type": "dakuon"},
    "び": {"romaji": "bi", "type": "dakuon"},
    "ぶ": {"romaji": "bu", "type": "dakuon"},
    "べ": {"romaji": "be", "type": "dakuon"},
    "ぼ": {"romaji": "bo", "type": "dakuon"},

    "ぱ": {"romaji": "pa", "type": "dakuon"},
    "ぴ": {"romaji": "pi", "type": "dakuon"},
    "ぷ": {"romaji": "pu", "type": "dakuon"},
    "ぺ": {"romaji": "pe", "type": "dakuon"},
    "ぽ": {"romaji": "po", "type": "dakuon"},

    # ---- Ảo âm (Yoon – âm ghép) ----
    "きゃ": {"romaji": "kya", "type": "yoon"},
    "きゅ": {"romaji": "kyu", "type": "yoon"},
    "きょ": {"romaji": "kyo", "type": "yoon"},

    "しゃ": {"romaji": "sha", "type": "yoon"},
    "しゅ": {"romaji": "shu", "type": "yoon"},
    "しょ": {"romaji": "sho", "type": "yoon"},

    "ちゃ": {"romaji": "cha", "type": "yoon"},
    "ちゅ": {"romaji": "chu", "type": "yoon"},
    "ちょ": {"romaji": "cho", "type": "yoon"},

    "にゃ": {"romaji": "nya", "type": "yoon"},
    "にゅ": {"romaji": "nyu", "type": "yoon"},
    "にょ": {"romaji": "nyo", "type": "yoon"},

    "ひゃ": {"romaji": "hya", "type": "yoon"},
    "ひゅ": {"romaji": "hyu", "type": "yoon"},
    "ひょ": {"romaji": "hyo", "type": "yoon"},

    "みゃ": {"romaji": "mya", "type": "yoon"},
    "みゅ": {"romaji": "myu", "type": "yoon"},
    "みょ": {"romaji": "myo", "type": "yoon"},

    "りゃ": {"romaji": "rya", "type": "yoon"},
    "りゅ": {"romaji": "ryu", "type": "yoon"},
    "りょ": {"romaji": "ryo", "type": "yoon"},
    
    "ぎゃ": {"romaji": "gya", "type": "yoon"},
    "ぎゅ": {"romaji": "gyu", "type": "yoon"},
    "ぎょ": {"romaji": "gyo", "type": "yoon"},

    "じゃ": {"romaji": "ja", "type": "yoon"},
    "じゅ": {"romaji": "ju", "type": "yoon"},
    "じょ": {"romaji": "jo", "type": "yoon"},

    "びゃ": {"romaji": "bya", "type": "yoon"},
    "びゅ": {"romaji": "byu", "type": "yoon"},
    "びょ": {"romaji": "byo", "type": "yoon"},

    "ぴゃ": {"romaji": "pya", "type": "yoon"},
    "ぴゅ": {"romaji": "pyu", "type": "yoon"},
    "ぴょ": {"romaji": "pyo", "type": "yoon"},
}

# ==========================
# KATAKANA WITH TYPE GROUPS
# ==========================

KATAKANA_TABLE = {
    # ---- 46 âm gốc ----
    "ア": {"romaji": "a", "type": "core"},
    "イ": {"romaji": "i", "type": "core"},
    "ウ": {"romaji": "u", "type": "core"},
    "エ": {"romaji": "e", "type": "core"},
    "オ": {"romaji": "o", "type": "core"},

    "カ": {"romaji": "ka", "type": "core"},
    "キ": {"romaji": "ki", "type": "core"},
    "ク": {"romaji": "ku", "type": "core"},
    "ケ": {"romaji": "ke", "type": "core"},
    "コ": {"romaji": "ko", "type": "core"},

    "サ": {"romaji": "sa", "type": "core"},
    "シ": {"romaji": "shi", "type": "core"},
    "ス": {"romaji": "su", "type": "core"},
    "セ": {"romaji": "se", "type": "core"},
    "ソ": {"romaji": "so", "type": "core"},

    "タ": {"romaji": "ta", "type": "core"},
    "チ": {"romaji": "chi", "type": "core"},
    "ツ": {"romaji": "tsu", "type": "core"},
    "テ": {"romaji": "te", "type": "core"},
    "ト": {"romaji": "to", "type": "core"},

    "ナ": {"romaji": "na", "type": "core"},
    "ニ": {"romaji": "ni", "type": "core"},
    "ヌ": {"romaji": "nu", "type": "core"},
    "ネ": {"romaji": "ne", "type": "core"},
    "ノ": {"romaji": "no", "type": "core"},

    "ハ": {"romaji": "ha", "type": "core"},
    "ヒ": {"romaji": "hi", "type": "core"},
    "フ": {"romaji": "fu", "type": "core"},
    "ヘ": {"romaji": "he", "type": "core"},
    "ホ": {"romaji": "ho", "type": "core"},

    "マ": {"romaji": "ma", "type": "core"},
    "ミ": {"romaji": "mi", "type": "core"},
    "ム": {"romaji": "mu", "type": "core"},
    "メ": {"romaji": "me", "type": "core"},
    "モ": {"romaji": "mo", "type": "core"},

    "ヤ": {"romaji": "ya", "type": "core"},
    "ユ": {"romaji": "yu", "type": "core"},
    "ヨ": {"romaji": "yo", "type": "core"},

    "ラ": {"romaji": "ra", "type": "core"},
    "リ": {"romaji": "ri", "type": "core"},
    "ル": {"romaji": "ru", "type": "core"},
    "レ": {"romaji": "re", "type": "core"},
    "ロ": {"romaji": "ro", "type": "core"},

    "ワ": {"romaji": "wa", "type": "core"},
    "ヲ": {"romaji": "wo", "type": "core"},
    "ン": {"romaji": "n", "type": "core"},

    # ---- Dakuon (biến âm) ----
    "ガ": {"romaji": "ga", "type": "dakuon"},
    "ギ": {"romaji": "gi", "type": "dakuon"},
    "グ": {"romaji": "gu", "type": "dakuon"},
    "ゲ": {"romaji": "ge", "type": "dakuon"},
    "ゴ": {"romaji": "go", "type": "dakuon"},

    "ザ": {"romaji": "za", "type": "dakuon"},
    "ジ": {"romaji": "ji", "type": "dakuon"},
    "ズ": {"romaji": "zu", "type": "dakuon"},
    "ゼ": {"romaji": "ze", "type": "dakuon"},
    "ゾ": {"romaji": "zo", "type": "dakuon"},

    "ダ": {"romaji": "da", "type": "dakuon"},
    "ヂ": {"romaji": "ji", "type": "dakuon"},
    "ヅ": {"romaji": "zu", "type": "dakuon"},
    "デ": {"romaji": "de", "type": "dakuon"},
    "ド": {"romaji": "do", "type": "dakuon"},

    "バ": {"romaji": "ba", "type": "dakuon"},
    "ビ": {"romaji": "bi", "type": "dakuon"},
    "ブ": {"romaji": "bu", "type": "dakuon"},
    "ベ": {"romaji": "be", "type": "dakuon"},
    "ボ": {"romaji": "bo", "type": "dakuon"},

    # ---- Handakuon ----
    "パ": {"romaji": "pa", "type": "dakuon"},
    "ピ": {"romaji": "pi", "type": "dakuon"},
    "プ": {"romaji": "pu", "type": "dakuon"},
    "ペ": {"romaji": "pe", "type": "dakuon"},
    "ポ": {"romaji": "po", "type": "dakuon"},

    # ---- Yoon (ảo âm / chữ nhỏ) ----
    "キャ": {"romaji": "kya", "type": "yoon"},
    "キュ": {"romaji": "kyu", "type": "yoon"},
    "キョ": {"romaji": "kyo", "type": "yoon"},

    "シャ": {"romaji": "sha", "type": "yoon"},
    "シュ": {"romaji": "shu", "type": "yoon"},
    "ショ": {"romaji": "sho", "type": "yoon"},

    "チャ": {"romaji": "cha", "type": "yoon"},
    "チュ": {"romaji": "chu", "type": "yoon"},
    "チョ": {"romaji": "cho", "type": "yoon"},

    "ニャ": {"romaji": "nya", "type": "yoon"},
    "ニュ": {"romaji": "nyu", "type": "yoon"},
    "ニョ": {"romaji": "nyo", "type": "yoon"},

    "ヒャ": {"romaji": "hya", "type": "yoon"},
    "ヒュ": {"romaji": "hyu", "type": "yoon"},
    "ヒョ": {"romaji": "hyo", "type": "yoon"},

    "ミャ": {"romaji": "mya", "type": "yoon"},
    "ミュ": {"romaji": "myu", "type": "yoon"},
    "ミョ": {"romaji": "myo", "type": "yoon"},

    "リャ": {"romaji": "rya", "type": "yoon"},
    "リュ": {"romaji": "ryu", "type": "yoon"},
    "リョ": {"romaji": "ryo", "type": "yoon"},

    "ギャ": {"romaji": "gya", "type": "yoon"},
    "ギュ": {"romaji": "gyu", "type": "yoon"},
    "ギョ": {"romaji": "gyo", "type": "yoon"},

    "ジャ": {"romaji": "ja", "type": "yoon"},
    "ジュ": {"romaji": "ju", "type": "yoon"},
    "ジョ": {"romaji": "jo", "type": "yoon"},

    "ビャ": {"romaji": "bya", "type": "yoon"},
    "ビュ": {"romaji": "byu", "type": "yoon"},
    "ビョ": {"romaji": "byo", "type": "yoon"},

    "ピャ": {"romaji": "pya", "type": "yoon"},
    "ピュ": {"romaji": "pyu", "type": "yoon"},
    "ピョ": {"romaji": "pyo", "type": "yoon"},
}

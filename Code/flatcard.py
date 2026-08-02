from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.shared import Cm

doc = Document()

# data
front = [
["あ","い","う","え","お"],
["か","き","く","け","こ"],
["さ","し","す","せ","そ"],
["た","ち","つ","て","と"],
["な","に","ぬ","ね","の"],
["は","ひ","ふ","へ","ほ"],
["ま","み","む","め","も"],
["や","","ゆ","","よ"],
["ら","り","る","れ","ろ"],
["わ","","を","","ん"],
["が","ぎ","ぐ","げ","ご"],
["ざ","じ","ず","ぜ","ぞ"],
["だ","ぢ","づ","で","ど"],
["ば","び","ぶ","べ","ぼ"],
["ぱ","ぴ","ぷ","ぺ","ぽ"],
["きゃ","きゅ","きょ","",""],
["しゃ","しゅ","しょ","",""],
["ちゃ","ちゅ","ちょ","",""],
["にゃ","にゅ","にょ","",""],
["ひゃ","ひゅ","ひょ","",""],
["みゃ","みゅ","みょ","",""],
["りゃ","りゅ","りょ","",""],
["ぎゃ","ぎゅ","ぎょ","",""],
["じゃ","じゅ","じょ","",""],
["びゃ","びゅ","びょ","",""],
["ぴゃ","ぴゅ","ぴょ","",""]
]

# romaji
def rev(r): return list(reversed(r))

back = [
rev(["a","i","u","e","o"]),
rev(["ka","ki","ku","ke","ko"]),
rev(["sa","shi","su","se","so"]),
rev(["ta","chi","tsu","te","to"]),
rev(["na","ni","nu","ne","no"]),
rev(["ha","hi","fu","he","ho"]),
rev(["ma","mi","mu","me","mo"]),
rev(["ya","","yu","","yo"]),
rev(["ra","ri","ru","re","ro"]),
rev(["wa","","o(wo)","","n"]),
rev(["ga","gi","gu","ge","go"]),
rev(["za","ji","zu","ze","zo"]),
rev(["da","ji","zu","de","do"]),
rev(["ba","bi","bu","be","bo"]),
rev(["pa","pi","pu","pe","po"]),
rev(["kya","kyu","kyo","",""]),
rev(["sha","shu","sho","",""]),
rev(["cha","chu","cho","",""]),
rev(["nya","nyu","nyo","",""]),
rev(["hya","hyu","hyo","",""]),
rev(["mya","myu","myo","",""]),
rev(["rya","ryu","ryo","",""]),
rev(["gya","gyu","gyo","",""]),
rev(["ja","ju","jo","",""]),
rev(["bya","byu","byo","",""]),
rev(["pya","pyu","pyo","",""])
]

def add(rows):
    t=doc.add_table(rows=len(rows), cols=5)
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=t.cell(i,j)
            c.text=v
            c.width=Cm(3)
            c.vertical_alignment=WD_ALIGN_VERTICAL.CENTER
            for p in c.paragraphs: p.alignment=1

add(front)
doc.add_page_break()
add(back)

doc.save("hiragana_flashcards.docx")
print("done")

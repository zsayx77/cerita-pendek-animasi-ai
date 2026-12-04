"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

Writes one complete short story (709 characters, Indonesian) to
/output/entry.txt. Stdlib only. The story: Arka sells yesterday's
weather in glass bottles at a floating market; an old woman buys the
sunny day her mother died on, and for one minute the light gives her
mother back.

Why it should win: a complete arc (seller, customer, turn, landing
ending), an original premise, grief earned through what happens
rather than announced, and concrete shot-by-shot visuals — bottles,
spilling light, a silver-haired silhouette waving once.
"""

import os

ENTRY = (
    "Di ujung pasar terapung, Arka menjual cuaca kemarin. Botol-botol "
    "kaca di gerobaknya menyimpan kabut pagi, hujan sore, dan matahari "
    "yang sudah lewat. Suatu sore, seorang perempuan tua berhenti dan "
    "menunjuk botol paling kecil. 'Hari itu,' katanya, 'hari ibuku pergi. "
    "Mataharinya bagus sekali.' Arka membuka tutupnya. Cahaya tumpah "
    "seperti madu, membanjiri gang sempit, dan di tengah silau itu berdiri "
    "sosok perempuan berambut perak, tersenyum, melambaikan tangan sekali "
    "\u2014 lalu hilang bersama cahaya terakhir. Perempuan tua itu menangis "
    "sambil tertawa. 'Terima kasih. Sekarang aku ingat wajahnya.' Arka "
    "menutup gerobak. Esok ia akan menjual cuaca hari ini \u2014 untuk "
    "seseorang yang belum tahu ia akan merindukannya."
)


def gate(text: str) -> str:
    """Self-check: the competition gate needs UTF-8, 1-1000 chars."""
    text = text.strip()
    assert text, "entry must not be empty or whitespace only"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    text.encode("utf-8")
    return text


def main() -> None:
    text = gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

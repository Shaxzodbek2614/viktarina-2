"""Viktorina o'yini — kirish nuqtasi. Ishga tushirish: python3 main.py"""

import sys

from oyin import ism_sorash, oyin_savollarini_tanlash, oyinni_otkazish
from storage import FaylXatosi, rekord_qoshish, rekordlarni_yuklash, savollarni_yuklash


def rekordlarni_korsatish():
    """Rekordlar jadvalini ekranga chiqaradi."""
    rekordlar = rekordlarni_yuklash()

    print("\n🏆 REKORDLAR")
    if not rekordlar:
        print("  Hozircha rekordlar yo'q. Birinchi bo'ling!")
        return

    for orin, rekord in enumerate(rekordlar, start=1):
        togri_qism = ""
        if "togri" in rekord and "jami" in rekord:
            togri_qism = f"  ({rekord['togri']}/{rekord['jami']})"
        print(f"  {orin:>2}. {rekord['ism']:<20} {rekord['ball']:>4} ball{togri_qism}  {rekord.get('sana', '')}")


def yangi_oyin():
    """Bitta o'yinni boshidan oxirigacha o'tkazadi va natijani rekordlarga yozadi."""
    savollar = oyin_savollarini_tanlash(savollarni_yuklash())
    ism = ism_sorash()
    print(f"\nOmad, {ism}! Jami {len(savollar)} ta savol.")

    natija = oyinni_otkazish(savollar)

    print("\n" + "=" * 40)
    print(f"O'yin tugadi, {ism}!")
    print(f"To'g'ri javoblar: {natija['togri']}/{natija['jami']}")
    print(f"Ballingiz: {natija['ball']}")

    orin = rekord_qoshish(ism, natija["ball"], natija["togri"], natija["jami"])
    if orin is None:
        print("Bu safar rekordlar jadvaliga kira olmadingiz. Yana urinib ko'ring!")
    elif orin == 1:
        print("🥇 Tabriklaymiz! Siz rekordlar jadvalida 1-o'rindasiz!")
    else:
        print(f"🏆 Siz rekordlar jadvalida {orin}-o'rindasiz!")
    print("=" * 40)


def menyu_tanlovini_sorash():
    """Menyuni ko'rsatadi va to'g'ri tanlov kiritilmaguncha qayta so'raydi."""
    print("\n===== VIKTORINA =====")
    print("1. O'yinni boshlash")
    print("2. Rekordlar")
    print("3. Chiqish")

    while True:
        tanlov = input("Tanlang (1-3): ").strip()
        if tanlov in ("1", "2", "3"):
            return tanlov
        print("  ⚠  Faqat 1, 2 yoki 3 ni kiriting.")


def main():
    """Asosiy menyu sikli."""
    while True:
        tanlov = menyu_tanlovini_sorash()
        if tanlov == "1":
            yangi_oyin()
        elif tanlov == "2":
            rekordlarni_korsatish()
        else:
            print("Xayr! 👋")
            return


if __name__ == "__main__":
    try:
        main()
    except FaylXatosi as xato:
        # Fayl xatosi yashirilmaydi: sababi aniq ko'rsatiladi va dastur xato kodi bilan tugaydi
        print(f"\n❌ Fayl xatosi: {xato}", file=sys.stderr)
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("\nO'yin to'xtatildi.")
        sys.exit(130)

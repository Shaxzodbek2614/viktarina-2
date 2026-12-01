"""O'yin mantig'i: savol berish, javobni tekshirish va ball hisoblash."""

import random

from storage import HARFLAR

# Har bir to'g'ri javob uchun beriladigan ball
BALL_HAR_JAVOB = 10

# Bitta o'yinda beriladigan savollar soni (bazada kamroq bo'lsa — hammasi beriladi)
OYINDAGI_SAVOLLAR_SONI = 10


def variantlarni_aralashtirish(savol):
    """Savol nusxasini variantlari aralashgan holda qaytaradi; to'g'ri javob harfi ham yangilanadi.

    Asl savol o'zgartirilmaydi, shuning uchun keyingi o'yinlarda ham to'g'ri ishlaydi.
    """
    togri_matn = savol["variantlar"][HARFLAR.index(savol["javob"].upper())]
    aralash_variantlar = random.sample(savol["variantlar"], len(savol["variantlar"]))
    return {
        "savol": savol["savol"],
        "variantlar": aralash_variantlar,
        "javob": HARFLAR[aralash_variantlar.index(togri_matn)],
    }


def oyin_savollarini_tanlash(savollar):
    """Bazadan tasodifiy savollarni tanlaydi va har birining variantlarini aralashtiradi."""
    soni = min(OYINDAGI_SAVOLLAR_SONI, len(savollar))
    return [variantlarni_aralashtirish(savol) for savol in random.sample(savollar, soni)]


def javob_sorash(variantlar_soni):
    """Foydalanuvchidan javob so'raydi va variant indeksini (0, 1, ...) qaytaradi.

    Harf (A, b, ...) yoki raqam (1, 2, ...) qabul qilinadi. Noto'g'ri kiritilsa
    o'yin yiqilmaydi — nima kiritish kerakligini aytib qayta so'raydi.
    """
    ruxsat_etilgan_harflar = HARFLAR[:variantlar_soni]

    while True:
        kiritilgan = input("Javobingiz: ").strip().upper()

        if len(kiritilgan) == 1 and kiritilgan in ruxsat_etilgan_harflar:
            return ruxsat_etilgan_harflar.index(kiritilgan)

        if kiritilgan.isdigit() and 1 <= int(kiritilgan) <= variantlar_soni:
            return int(kiritilgan) - 1

        if not kiritilgan:
            print("  ⚠  Hech narsa kiritilmadi.", end=" ")
        else:
            print(f"  ⚠  \"{kiritilgan}\" — bunday variant yo'q.", end=" ")
        print(f"{', '.join(ruxsat_etilgan_harflar)} harflaridan birini kiriting.")


def savolni_korsatish(savol, raqam, jami):
    """Savol matni va variantlarini ekranga chiqaradi."""
    print(f"\n— {raqam}/{jami}-savol —")
    print(savol["savol"])
    for harf, variant in zip(HARFLAR, savol["variantlar"]):
        print(f"  {harf}) {variant}")


def oyinni_otkazish(savollar):
    """Berilgan savollarni ketma-ket so'raydi va natijani lug'at ko'rinishida qaytaradi."""
    jami = len(savollar)
    togri_javoblar = 0

    for raqam, savol in enumerate(savollar, start=1):
        savolni_korsatish(savol, raqam, jami)

        tanlangan = javob_sorash(len(savol["variantlar"]))
        togri_indeks = HARFLAR.index(savol["javob"].upper())

        if tanlangan == togri_indeks:
            togri_javoblar += 1
            print(f"  ✅ To'g'ri! +{BALL_HAR_JAVOB} ball")
        else:
            togri_harf = HARFLAR[togri_indeks]
            togri_matn = savol["variantlar"][togri_indeks]
            print(f"  ❌ Noto'g'ri. To'g'ri javob: {togri_harf}) {togri_matn}")

    return {
        "togri": togri_javoblar,
        "jami": jami,
        "ball": togri_javoblar * BALL_HAR_JAVOB,
    }


def ism_sorash():
    """O'yinchi ismini so'raydi; bo'sh ism kiritilsa qayta so'raydi."""
    while True:
        ism = input("Ismingizni kiriting: ").strip()
        if ism:
            return ism[:30]
        print("  ⚠  Ism bo'sh bo'lmasligi kerak.")

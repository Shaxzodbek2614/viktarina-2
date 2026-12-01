"""Fayllar bilan ishlash: savollarni o'qish, rekordlarni o'qish va saqlash."""

import json
import os
from datetime import datetime
from pathlib import Path

# Fayllar main.py qayerdan ishga tushirilishidan qat'i nazar shu papkadan o'qiladi
LOYIHA_PAPKASI = Path(__file__).resolve().parent
SAVOLLAR_FAYLI = LOYIHA_PAPKASI / "savollar.json"
REKORDLAR_FAYLI = LOYIHA_PAPKASI / "rekordlar.json"

# Rekordlar jadvalida saqlanadigan eng ko'p natijalar soni
REKORDLAR_SONI = 10
HARFLAR = "ABCDEF"


class FaylXatosi(Exception):
    """Fayl topilmasa yoki ichidagi ma'lumot noto'g'ri bo'lsa ko'tariladi."""


def json_fayl_oqish(fayl_yoli):
    """JSON faylni o'qiydi. Xato bo'lsa, fayl nomi va sababini aytib FaylXatosi ko'taradi."""
    try:
        with open(fayl_yoli, encoding="utf-8") as fayl:
            return json.load(fayl)
    except FileNotFoundError as xato:
        raise FaylXatosi(f"Fayl topilmadi: {fayl_yoli}") from xato
    except json.JSONDecodeError as xato:
        raise FaylXatosi(
            f"{fayl_yoli.name} faylida JSON xatosi: "
            f"{xato.lineno}-qator, {xato.colno}-ustun — {xato.msg}"
        ) from xato


def savolni_tekshirish(savol, raqam):
    """Bitta savolning tuzilishi to'g'riligini tekshiradi, noto'g'ri bo'lsa xato beradi."""
    joy = f"savollar.json, {raqam}-savol"

    if not isinstance(savol, dict):
        raise FaylXatosi(f"{joy}: savol {{...}} ko'rinishidagi obyekt bo'lishi kerak.")

    matn = savol.get("savol")
    if not isinstance(matn, str) or not matn.strip():
        raise FaylXatosi(f"{joy}: \"savol\" maydoni bo'sh yoki yo'q.")

    variantlar = savol.get("variantlar")
    if not isinstance(variantlar, list) or not 2 <= len(variantlar) <= len(HARFLAR):
        raise FaylXatosi(
            f"{joy}: \"variantlar\" 2 tadan {len(HARFLAR)} tagacha bo'lgan ro'yxat bo'lishi kerak."
        )
    if not all(isinstance(variant, str) and variant.strip() for variant in variantlar):
        raise FaylXatosi(f"{joy}: har bir variant bo'sh bo'lmagan matn bo'lishi kerak.")

    javob = savol.get("javob")
    ruxsat_etilgan_harflar = HARFLAR[: len(variantlar)]
    if not isinstance(javob, str) or javob.upper() not in ruxsat_etilgan_harflar:
        raise FaylXatosi(
            f"{joy}: \"javob\" quyidagi harflardan biri bo'lishi kerak: "
            f"{', '.join(ruxsat_etilgan_harflar)} (hozir: {javob!r})."
        )


def savollarni_yuklash(fayl_yoli=SAVOLLAR_FAYLI):
    """savollar.json dan savollar ro'yxatini o'qiydi va har birini tekshiradi."""
    savollar = json_fayl_oqish(fayl_yoli)

    if not isinstance(savollar, list) or not savollar:
        raise FaylXatosi(f"{fayl_yoli.name}: kamida bitta savoldan iborat ro'yxat bo'lishi kerak.")

    for raqam, savol in enumerate(savollar, start=1):
        savolni_tekshirish(savol, raqam)

    return savollar


def rekordlarni_yuklash(fayl_yoli=REKORDLAR_FAYLI):
    """rekordlar.json dan rekordlar ro'yxatini o'qiydi.

    Fayl hali yaratilmagan bo'lsa — bu xato emas, bo'sh ro'yxat qaytadi.
    Fayl buzilgan bo'lsa — jimgina tozalanmaydi, aniq xato ko'tariladi.
    """
    if not fayl_yoli.exists():
        return []

    rekordlar = json_fayl_oqish(fayl_yoli)

    if not isinstance(rekordlar, list):
        raise FaylXatosi(f"{fayl_yoli.name}: ichida ro'yxat ([...]) bo'lishi kerak.")

    for raqam, rekord in enumerate(rekordlar, start=1):
        if (
            not isinstance(rekord, dict)
            or not isinstance(rekord.get("ism"), str)
            or not isinstance(rekord.get("ball"), int)
        ):
            raise FaylXatosi(
                f"{fayl_yoli.name}, {raqam}-yozuv: \"ism\" (matn) va \"ball\" (butun son) bo'lishi kerak."
            )

    return rekordlar


def rekordlarni_saqlash(rekordlar, fayl_yoli=REKORDLAR_FAYLI):
    """Rekordlarni faylga yozadi.

    Avval vaqtinchalik faylga yoziladi, keyin almashtiriladi — yozish o'rtasida
    dastur to'xtasa ham eski rekordlar buzilmaydi.
    """
    vaqtinchalik_fayl = fayl_yoli.with_suffix(".tmp")
    with open(vaqtinchalik_fayl, "w", encoding="utf-8") as fayl:
        json.dump(rekordlar, fayl, ensure_ascii=False, indent=2)
        fayl.write("\n")
    os.replace(vaqtinchalik_fayl, fayl_yoli)


def rekord_qoshish(ism, ball, togri_javoblar, jami_savollar, fayl_yoli=REKORDLAR_FAYLI):
    """Yangi natijani rekordlarga qo'shadi va eng yaxshi 10 tasini saqlaydi.

    Natija jadvalga kirsa uning o'rnini (1, 2, ...), kirmasa None qaytaradi.
    Ballar teng bo'lsa, oldinroq erishilgan natija yuqorida turadi.
    """
    rekordlar = rekordlarni_yuklash(fayl_yoli)

    yangi_rekord = {
        "ism": ism,
        "ball": ball,
        "togri": togri_javoblar,
        "jami": jami_savollar,
        "sana": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    rekordlar.append(yangi_rekord)
    rekordlar.sort(key=lambda rekord: rekord["ball"], reverse=True)
    rekordlar = rekordlar[:REKORDLAR_SONI]

    rekordlarni_saqlash(rekordlar, fayl_yoli)

    for orin, rekord in enumerate(rekordlar, start=1):
        if rekord is yangi_rekord:
            return orin
    return None

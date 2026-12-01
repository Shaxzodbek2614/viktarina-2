# Viktorina o'yini

Terminalda ishlaydigan Python viktorina o'yini. Savollar `savollar.json` faylidan o'qiladi, har bir to'g'ri javob uchun ball beriladi, eng yaxshi natijalar esa `rekordlar.json` faylida saqlanadi.

## Imkoniyatlar

- **Tasodifiy savollar va variantlar**: Har bir o'yinda bazadan tasodifiy 10 tagacha savol tanlanadi va variantlar tartibi aralashtiriladi.
- **Qulay javob kiritish**: Javobni harf (`A`, `B`, ...) yoki raqam (`1`, `2`, ...) ko'rinishida kiritish mumkin; noto'g'ri kiritilganda o'yin to'xtamasdan qayta so'raydi.
- **Ball va rekordlar jadvali**: Har bir to'g'ri javob uchun `10` ball beriladi, eng yaxshi 10 ta natija `rekordlar.json` da saqlanadi.
- **Xatolarni aniq ko'rsatish**: `savollar.json` yoki `rekordlar.json` topilmasa yo tuzilishi buzilgan bo'lsa, fayl nomi va sababi aniq ko'rsatiladi.
- **Tashqi kutubxonalarsiz**: Faqat Python 3 standart kutubxonasidan foydalaniladi.

## Talablar

- Python 3

## Ishga tushirish

```bash
python3 main.py
```

Dastur ishga tushganda asosiy menyu ochiladi:
1. O'yinni boshlash
2. Rekordlar
3. Chiqish

## Fayl tuzilmasi

| Fayl | Vazifasi |
|------|----------|
| `main.py` | Kirish nuqtasi: menyu, o'yinni boshlash, rekordlarni ko'rsatish |
| `oyin.py` | O'yin mantig'i: savol berish, javobni tekshirish, ball hisoblash |
| `storage.py` | Fayllar bilan ishlash: savollarni o'qish, rekordlarni o'qish va saqlash |
| `savollar.json` | Savollar bazasi |
| `rekordlar.json` | Eng yaxshi 10 ta natija |
| `CLAUDE.md` | Loyiha yo'riqnomasi va kod yozish qoidalari |

## Savol formati (`savollar.json`)

```json
{
  "savol": "O'zbekistonning poytaxti qaysi shahar?",
  "variantlar": ["Samarqand", "Toshkent", "Buxoro", "Xiva"],
  "javob": "B"
}
```

- `variantlar` — 2 tadan 6 tagacha bo'sh bo'lmagan matnlar ro'yxati.
- `javob` — to'g'ri variantning harfi (`A`–`F`).

# Viktorina o'yini — loyiha yo'riqnomasi

Terminalda ishlaydigan Python viktorina o'yini. Savollar `savollar.json` dan o'qiladi,
har bir to'g'ri javob uchun ball beriladi, eng yaxshi natijalar `rekordlar.json` da saqlanadi.

## Ishga tushirish

```bash
python3 main.py
```

Tashqi kutubxonalar kerak emas — faqat Python 3 standart kutubxonasi.

## Fayl tuzilmasi

| Fayl | Vazifasi |
|------|----------|
| `main.py` | Kirish nuqtasi: menyu, o'yinni boshlash, rekordlarni ko'rsatish |
| `oyin.py` | O'yin mantig'i: savol berish, javobni tekshirish, ball hisoblash |
| `storage.py` | Fayllar bilan ishlash: savollarni o'qish, rekordlarni o'qish/saqlash |
| `savollar.json` | Savollar bazasi |
| `rekordlar.json` | Eng yaxshi 10 ta natija |

## Savol formati (`savollar.json`)

```json
{
  "savol": "O'zbekistonning poytaxti qaysi shahar?",
  "variantlar": ["Samarqand", "Toshkent", "Buxoro", "Xiva"],
  "javob": "B"
}
```

- `variantlar` — 2 tadan 6 tagacha.
- `javob` — to'g'ri variantning harfi (A, B, C, ...).

## Kod yozish qoidalari

1. **Izohlar o'zbek tilida.** Docstring va `#` izohlar faqat o'zbekcha (lotin yozuvida) yoziladi.
2. **Funksiya nomlari tushunarli.** O'zbekcha, `snake_case`, nima qilishini aytib turadi:
   `savollarni_yuklash`, `javob_sorash`, `rekord_qoshish`. `f1`, `ishla`, `data2` kabi nomlar taqiqlanadi.
3. **Xatolarni yashirmaslik.**
   - `except: pass` yoki sababini aytmaydigan bo'sh `except` yozilmaydi.
   - Fayl topilmasa yoki JSON buzilgan bo'lsa — fayl nomi, qator raqami va sababi bilan aniq xabar chiqariladi.
     Buzilgan faylni jimgina bo'sh fayl bilan almashtirish taqiqlanadi.
   - Foydalanuvchi noto'g'ri harf yoki variant kiritsa — o'yin yiqilmaydi, nima kiritish kerakligini aytib qayta so'raydi.
4. **Har bir o'zgarishdan keyin 3 gapda tushuntirish:**
   1-gap — nima o'zgardi, 2-gap — qaysi fayl(lar)da, 3-gap — nima uchun yoki qanday tekshirildi.

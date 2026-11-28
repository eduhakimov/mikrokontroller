# mikrokontroller — QA jurnali

## Tekshiruv usullari (2026-11-28)
- Avtomatik brauzer sinovi (`sinov_brauzer.py`): har sahifa headless Chrome'da ochildi, har vidjet yechim bilan sinaldi (JS xatolar, test natijalari).
- DOM sinovi (390 px va 1280 px): konsol xatolari, buzuq rasm, target'siz tashqi havola, gorizontal toshish, © va profil havolasi.
- Statik sinov: h2 sarlavhalar fan dasturi rejasi bilan aynan mos, emoji yo‘q, Mustaqil ish bandi `kurs.py` dan aynan.
- `tekshir.py`: barcha Python/SQL yechimlari testlardan o‘tadi.
- Mazmun tekshiruvi: har bir dars to‘liq o‘qildi (fakt, test kalitlari, imlo) — agentlar topdi, men tasdiqlab tuzatdim.

## Umumiy tuzatishlar
- Mobil ekranda yuqori panel toshishi — dvigatelda tuzatildi (asos.css, dvigatel egasi).
- `data-sub="Lugʻat"` (U+02BB) → `Lug‘at` (U+2018) barcha darslarda.
- `<table>` lar `.table-wrap` ichiga olindi (telefonda gorizontal aylantirish).
- Checklist (`ul.checklist`) telefonda toshishi — dvigatel egasiga yuborildi.

## Tuzatilgan nuqsonlar
- a13 (w-trials): GFX wrap — «AB» yuqorida, «C» keyingi qatorda (oldin «A»/«BC»).
- a17 (w-trials): float 1.25 → int o‘qilganda 0 — kalit 3 → 2; EEPROM vaqti 17/22 daqiqa izohi.
- m07: analogWrite(>255) 255 ga «kesilmaydi», 256 ga bo‘lingandagi qoldiq olinadi.
- m10: «14 bayt» → «13 bayt»; m15: Patriot ~100 soat; m14: 2 KB ≈ 13 ta SMS; m11: EEPROM bayt bo‘yicha yoziladi.
- a10: ESP32 ECHO bo‘luvchisi 1k/2k (3,33 V, xavfli) → 2,2k/3,3k (m03 bilan mos).
- a12, a14 raqamlar; a19 grammatika; imlo: m04, m13, a01, a06/a07 («front»).
- Qoldirildi: birliklar (mkS/mks, Gs/Hz) va «millisoniya» — o‘zbekcha to‘g‘ri variantlar.
## Brauzer: 36/36 sahifa JS xatosiz.

# -*- coding: utf-8 -*-
# «Mikrokontroller va dasturlash» darsligi sozlamalari (temalar.py yaratgan; qo‘lda tahrirlash mumkin)
PREFIKS = 'mk'
PROG = 'mk'
LOGO = 'µC'
KICKER = 'Mikrokontrollerlar · Arduino'
CHIP = '<span class="chip">:ik-kompyuter: <b>Plata simulyatorlari</b> · brauzerda</span>'
RANG = '#07130D'
TEMA_STANDART = 'dark'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=IBM+Plex+Sans:wght@400;600&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
HERO_MATN = 'LED yoqish, tugma, datchik, motor va displey — mikrokontrollerni brauzerdagi virtual plata va sxemalarda dasturlab, so‘ng haqiqiy Arduino’da takrorlaysiz.'
TAVSIF = 'Mikrokontrollerlarni brauzerdagi plata va sxema simulyatorlari bilan o‘rgatuvchi darslik.'
XUSUSIYATLAR = [
    (':ik-oyin:', 'Interaktiv tajriba', 'Har bir darsda simulyator va vidjetlar: sinab ko‘rib, o‘zgartirib o‘rganasiz.'),
    (':ik-tekshir:', 'Darhol tekshiruv', 'Testlar va topshiriqlar natijasi shu zahoti ko‘rinadi, xatolar tushuntiriladi.'),
    (':ik-tez:', 'Qisqa va aniq', 'Mavzu kichik bloklarga bo‘lingan: hayotiy misol, tushuntirish, mashq.'),
    (':ik-royxat:', 'Fan dasturiga mos', 'Dars nomlari va rejalari tasdiqlangan fan dasturidan so‘zma-so‘z.'),
    (':ik-yuborish:', 'Vazifa topshirish', 'Natijani rasmga olib, Discord’dagi dars postiga yuborasiz.'),
]
MODULLAR = [
    ('Ma’ruza darslari', [('m', i) for i in range(1, 16)]),
    ('Laboratoriya ishlari', [('a', i) for i in range(1, 22)]),
]
USLUB = 'Elektronika ustaxonasi — maket plata va ossillograf'
MASKOT = ''  # emoji o‘rniga tema.css dagi SVG maskot

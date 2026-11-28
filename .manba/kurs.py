# -*- coding: utf-8 -*-
FAN = {
    "nom": "Mikrokontroller va dasturlash",
    "kod": "MKD2706",
    "yonalish": "60610500 – Kompyuter injiniringi: “AT-servis”",
    "shakl": "kunduzgi",
    "kurs": "4-kurs", "semestr": "7-semestr", "kredit": 6,
    "soat": "180 soat: 30 soat ma’ruza, 42 soat laboratoriya, 108 soat mustaqil ta’lim",
    "manba": r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Kunduzgi\Mikrokontroller va dasturlash (2).pdf",
    "tuzuvchi": "M.Abdumannopov – Andijon davlat universiteti “Kompyuter injiniringi” kaferasi dotsent v.b.",
    "maqsad": "Fanning maqsadi – talabalarga mikrokontrollerlarning ishlash prinsiplari, Arduino, ESP8266 va ESP32 platformalarining tuzilishi va imkoniyatlari, ularni dasturlash asoslari, sensor, aktuator va displeylar bilan ishlash usullarini o‘rgatish hamda talabalarda mikrokontrollerlar asosida raqamli va analog qurilmalarni boshqarish, aloqa protokollaridan foydalanish, IoT qurilmalarini yaratish va ularni bulutli platformalar bilan integratsiya qilish bo‘yicha amaliy ko‘nikmalarni shakllantirishdan iborat.",
}
AMALIY_TUR = "laboratoriya"
MARUZA = [
    (2, "Mikrokontroller va dasturlash fanining maqsadi, vazifalari va zamonaviy qo‘llanilishi.", [
        "Mikrokontroller va o‘rnatilgan tizimlar haqida umumiy tushuncha.",
        "Fanning maqsadi, vazifalari va o‘rganish obyekti.",
        "Mikrokontrollerlarning zamonaviy sohalarda qo‘llanilishi.",
        "Mikrokontrollerlarni dasturlashning rivojlanish istiqbollari. [1, 3, 5, 6]"]),
    (2, "Mikrokontroller arxitekturasi: CPU, xotira, portlar va shinalar.", [
        "Mikrokontrollerning umumiy arxitekturasi.",
        "Markaziy protsessor (CPU) va uning vazifalari.",
        "Xotira turlari: Flash, SRAM va EEPROM.",
        "Portlar, registrlar va ma’lumotlar shinasi. [1, 2, 4]"]),
    (2, "AVR va ESP32 mikrokontrollerlari imkoniyatlari va taqqoslanishi.", [
        "AVR mikrokontrollerlari oilasi va ularning xususiyatlari.",
        "ESP32 mikrokontrollerining apparat imkoniyatlari.",
        "AVR va ESP32 mikrokontrollerlarini taqqoslash.",
        "Amaliy loyihalarda mikrokontroller tanlash mezonlari. [2, 3, 4]"]),
    (2, "Arduino dasturlash muhiti va Wokwi simulyatori bilan ishlash.", [
        "Arduino IDE ning imkoniyatlari va interfeysi.",
        "Arduino dasturining tuzilishi (setup() va loop()).",
        "Wokwi onlayn simulyatori va uning afzalliklari.",
        "Arduino va Wokwi muhitida dasturlarni yaratish hamda sinovdan o‘tkazish. [2, 4, 5, 6]"]),
    (2, "Raqamli kirish-chiqish portlari va GPIO bilan ishlash.", [
        "GPIO portlari va ularning tuzilishi.",
        "Digital Input va Digital Output rejimlari.",
        "pinMode(), digitalWrite() va digitalRead() funksiyalari.",
        "GPIO portlaridan amaliy foydalanish. [3, 5, 6]"]),
    (2, "Taymerlar, hisoblagichlar va uzilishlar (Interrupt).", [
        "Taymerlar va hisoblagichlar haqida umumiy tushuncha.",
        "Mikrokontrollerlarda taymerlarning ishlash prinsipi.",
        "Uzilishlar (Interrupt) va ularning turlari.",
        "Taymer va uzilishlardan amaliy dasturlashda foydalanish. [3, 5, 6]"]),
    (2, "PWM signallari va servo hamda motorlarni boshqarish.", [
        "PWM (Pulse Width Modulation) texnologiyasining ishlash prinsipi.",
        "PWM yordamida LED va motorlarni boshqarish.",
        "Servo motorlarning tuzilishi va boshqarish usullari.",
        "DC motorlarni mikrokontroller yordamida boshqarish. [2, 3, 4, 5]"]),
    (2, "Analog signallar, ADC va sensorlardan ma’lumot olish.", [
        "Analog va raqamli signallar.",
        "ADC (Analog-to-Digital Converter) ishlash prinsipi.",
        "Analog sensorlardan ma’lumotlarni o‘qish.",
        "Sensor ma’lumotlarini qayta ishlash va qo‘llash. [3, 5, 6]"]),
    (2, "LCD, OLED va 7 segmentli indikatorlar bilan ishlash.", [
        "Displey va indikatorlar haqida umumiy tushuncha.",
        "LCD 16×2 displeyi bilan ishlash.",
        "OLED displeylar va ularning afzalliklari.",
        "7 segmentli indikatorlarni boshqarish. [1, 4, 5]"]),
    (2, "UART, SPI va I2C aloqa protokollari.", [
        "Ketma-ket aloqa protokollari haqida umumiy tushuncha.",
        "UART protokoli va Serial kommunikatsiya.",
        "SPI va I2C protokollarining ishlash prinsipi.",
        "UART, SPI va I2C protokollarini taqqoslash. [2, 3, 5]"]),
    (2, "EEPROM va Flash xotira bilan ishlash.", [
        "Mikrokontroller xotiralari va ularning turlari.",
        "EEPROM xotirasining tuzilishi va ishlash prinsipi.",
        "Flash xotiraning xususiyatlari va qo‘llanilishi.",
        "EEPROM va Flash xotiralar bilan dasturiy ishlash. [3, 4, 6]"]),
    (2, "ESP32 asosida Wi Fi va Bluetooth texnologiyalari.", [
        "ESP32 mikrokontrollerining umumiy tavsifi.",
        "ESP32 da Wi-Fi texnologiyasidan foydalanish.",
        "ESP32 da Bluetooth (Classic va BLE) texnologiyalari.",
        "ESP32 asosida simsiz qurilmalarni dasturlash. [1, 5, 6]"]),
    (2, "IoT tushunchasi va mikrokontrollerlarda tarmoq orqali ma’lumot uzatish.", [
        "IoT (Internet of Things) tushunchasi va arxitekturasi.",
        "Mikrokontrollerlarda tarmoq orqali ma’lumot almashish.",
        "MQTT, HTTP va bulut platformalari bilan ishlash.",
        "IoT texnologiyalarining amaliy qo‘llanilishi. [1, 3, 5, 6]"]),
    (2, "Mikrokontroller dasturlarini optimallashtirish, energiya samaradorligi va quvvat boshqaruvi.", [
        "Mikrokontroller dasturlarini optimallashtirish usullari.",
        "Energiya samaradorligini oshirish tamoyillari.",
        "Quvvat boshqaruvi va kam quvvatli ishlash rejimlari.",
        "Resurslardan samarali foydalanish usullari. [1, 2, 3]"]),
    (2, "Mikrokontroller dasturlarini testlash, diagnostika va xatolarni bartaraf etish.", [
        "Mikrokontroller dasturlarini testlashning maqsadi va usullari.",
        "Dasturiy va apparat xatolarini aniqlash.",
        "Diagnostika vositalari va Debug usullari.",
        "Xatolarni tahlil qilish va bartaraf etish texnologiyalari. [1, 4, 5]"]),
]
AMALIY = [
    (2, "Arduino IDE va Wokwi muhitini o‘rnatish va sozlash."),
    (2, "LED ni yoqish, o‘chirish va Blink dasturini yaratish."),
    (2, "Tugma (Button) orqali LED boshqarish."),
    (2, "Svetofor algoritmini mikrokontrollerda dasturlash."),
    (2, "Buzzer yordamida tovush signallarini hosil qilish."),
    (2, "Potensiometr orqali analog signalni o‘qish."),
    (2, "PWM yordamida LED yorqinligini boshqarish."),
    (2, "Servo motorni boshqarish."),
    (2, "DC motorni tranzistor yoki driver orqali boshqarish."),
    (2, "Ultrasonik sensor yordamida masofani o‘lchash."),
    (2, "Harorat va namlik sensoridan ma’lumot olish (DHT11/DHT22)."),
    (2, "LCD 16×2 displeyda ma’lumot chiqarish."),
    (2, "OLED displeyda grafik va matn chiqarish."),
    (2, "I2C protokoli orqali sensor ulash."),
    (2, "SPI protokoli orqali modul bilan ishlash."),
    (2, "UART orqali kompyuter bilan ma’lumot almashish."),
    (2, "EEPROM ga ma’lumot yozish va o‘qish."),
    (2, "ESP32 ni Wi Fi tarmog‘iga ulash."),
    (2, "ESP32 orqali veb-server yaratish."),
    (2, "IoT platformasiga sensor ma’lumotlarini yuborish (MQTT/Blynk/ThingSpeak)."),
    (2, "Kompleks laboratoriya ishi: sensorlar, aktuatorlar va displeylarni integratsiyalash."),
]
MUSTAQIL = [
    (6, "Arduino platformasida LEDni boshqarish loyihasini bajarish."),
    (6, "Tugma yordamida LEDni boshqarish qurilmasini tayyorlash."),
    (6, "Arduino asosida aqlli svetofor modelini qilish."),
    (6, "Yorug‘lik sensoriga asoslangan avtomatik yoritish tizimini ishlab chiqish."),
    (6, "Harorat sensoridan foydalanib raqamli termometr tayyorlash."),
    (6, "Harorat va namlikni o‘lchovchi monitoring tizimini qilish."),
    (6, "Ultratovush sensori yordamida parkovka yordamchisi qurilmasini ishlab chiqish."),
    (6, "Tuproq namligi sensoriga asoslangan avtomatik sug‘orish tizimini tayyorlash."),
    (6, "PIR sensori yordamida harakatni aniqlash tizimini qilish."),
    (6, "LCD/OLED displey yordamida sensor ma’lumotlarini aks ettirish loyihasini bajarish."),
    (6, "Servo motor va sensor asosida avtomatik eshik modelini tayyorlash."),
    (6, "ESP32 yordamida Wi-Fi orqali qurilmani boshqarish tizimini ishlab chiqish."),
    (6, "ESP32 Bluetooth imkoniyatlaridan foydalanib qurilmani masofadan boshqarish."),
    (6, "Blynk yoki ThingSpeak platformasida IoT monitoring tizimini tayyorlash."),
    (6, "MQTT protokoli asosida sensor ma’lumotlarini uzatish loyihasini qilish."),
    (6, "ESP32 asosida aqlli xona modelini ishlab chiqish."),
    (6, "Wokwi muhitida sensor, displey va aktuatorlardan iborat virtual qurilma tayyorlash."),
    (6, "Sensor va IoT texnologiyalari asosida yakuniy integratsion loyiha bajarish."),
]
TN = [
    "mikrokontrollerlarning tuzilishi, ishlash prinsiplari va qo‘llanilish sohalarini biladi;",
    "Arduino, ESP8266 va ESP32 platformalarining imkoniyatlaridan foydalanib dastur ishlab chiqishni qila oladi;",
    "raqamli va analog signallarni qayta ishlash, ADC va PWM texnologiyalaridan foydalanishni biladi;",
    "sensorlar, aktuatorlar, displeylar va xotira qurilmalarini mikrokontrollerga ulash hamda boshqarishni qila oladi;",
    "UART, SPI, I2C, Wi-Fi va Bluetooth aloqa texnologiyalaridan foydalanishni biladi;",
    "IoT qurilmalarini bulutli platformalar bilan integratsiya qilish va mikrokontroller dasturlarini optimallashtirishni qila oladi;",
    "Arduino IDE muhitida mikrokontrollerlar uchun dasturlar yaratish va ishga tushirishni qila oladi;",
    "raqamli va analog portlar yordamida elektron komponentlarni boshqarishni amalga oshira oladi;",
    "sensorlardan ma’lumotlarni olish, qayta ishlash va aktuatorlarni boshqarishni qila oladi;",
    "mikrokontroller asosida IoT qurilmalarini yaratish, testlash va sozlashni amalga oshira oladi.",
]
ADABIYOT = [
    "Asosiy adabiyotlar",
    "1. Xusanov S.N., Ibragimov I. Mikrokontrollerlarni dasturlash. O‘quv qo‘llanma. – “Intellekt” nashriyoti, 2025. - 185 b.",
    "2. A.Turakulov, F.Mullajonova. Avtomatlashtirishda mikrokontrollerlardan foydalanish. O‘quv qo‘llanma. – “Arjumand media” nashriyoti, 2020. - 120 b.",
    "3. Matyakubov K.K., Butunov J.R. Robototexnika asoslari. Darslik. – “Sarbon LLS”, 2024. - 224 b.",
    "4. Sultonov R.O., Matyakubov K.K. Robototexnika asoslari. O‘quv qo‘llanma. – “Nazokatxon ziyo print”, 2023. - 124 b.",
    "5. E.A.Lee and S.A.Seshia. Introduction to Embedded Systems - A Cyber-Physical Systems Approach. Second Edition. MIT Press, 2017. – 580 p. https://ptolemy.berkeley.edu/books/leeseshia/releases/LeeSeshia_DigitalV2_3.pdf (TOP-300)",
    "Qo‘shimcha adabiyotlar",
    "6. B.S.Maxmadiyev. Mikrokontrollerlarni dasturlash asoslari. Ma’ruzalar matni. – Qarshi: Qarshi muhandislik-iqtisodiyot instituti, 2023. - 129 b.",
    "7. Bo‘ronova G.Yo. Virtual robototexnika. O‘quv qo‘llanma. – “Durdona” nashriyoti, 2022. - 140 b.",
    "8. Marwedel, P. Embedded System Design: Embedded Systems Foundations of Cyber-Physical Systems, and the Internet of Things. 4th ed. – Cham: Springer, 2021. - 433 p.",
    "Axborot manbalari",
    "9. https://www.arduino.cc/ – Arduino platformasi, qurilmalari, dasturlash va loyihalar bo‘yicha ma’lumotlar.",
    "10. https://docs.arduino.cc/ – Arduino IDE, dasturlash tili, kutubxonalar va mikrokontrollerlar bo‘yicha rasmiy hujjatlar.",
    "11. https://wokwi.com/ – Arduino, ESP32 va boshqa mikrokontrollerlarni virtual muhitda dasturlash va elektron sxemalarni simulyatsiya qilish platformasi.",
    "12. https://docs.espressif.com/ – ESP8266 va ESP32 mikrokontrollerlari, Wi-Fi, Bluetooth va IoT texnologiyalari bo‘yicha rasmiy hujjatlar.",
    "13. https://docs.blynk.io/ – Arduino, ESP8266 va ESP32 asosida IoT qurilmalarini bulutli platformaga ulash va boshqarish bo‘yicha qo‘llanmalar.",
    "14. https://mqtt.org/ – IoT qurilmalari o‘rtasida ma’lumot almashish uchun MQTT protokoli bo‘yicha rasmiy axborot manbasi.",
]
MOSLIK = [
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Kunduzgi\Mikrokontroller va dasturlash (2).pdf",
     "ASOS: muqovada 60610500 – Kompyuter injiniringi: “AT-servis”, kunduzgi, 4-kurs; jadvalda MKD2706, 7-semestr, tartib raqami 60610100 – 2, Tanlov, 6 kredit, 180 soat (30 M / 42 Lab / 108 MT); 15 ma’ruza, 21 laboratoriya, 18 mustaqil; 10 TN; 14 adabiyot; tuzuvchi M.Abdumannopov (oxirida M.I.Abdumannopov)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\2-kurs kunduzgi\Mikrokontroller va dasturlash.pdf",
     "60610100 – Axborot tizimlari va texnologiyalari, kunduzgi, 2-kurs; MKD2406, 4-semestr, 6 kredit, 180 soat (30 M / 42 Lab / 108 MT); kitob yoyilmasi skani. Maqsad, vazifalar, TN, 15 ma’ruza, 18 mustaqil ta’lim va adabiyotlar asosiysi bilan bir xil; boshlang‘ich bilimlarda faqat (DAS1110) Dasturlash. 21 laboratoriya ishi qisman boshqacha: L1 «Arduino IDE va Wokwi simulyatorini o‘rnatish hamda birinchi dasturni yaratish», L5 «RGB LED bilan ishlash», L14 «Fotorezistor (LDR) yordamida yorug‘likni o‘lchash», L19 «ESP32 ni Wi-Fi tarmog‘iga ulash va veb-sahifa yaratish», L21 «Mikrokontroller tizimlarida qurilmalarni kompleks boshqarish» va h.k."),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Masofaviy\Mikrokontroller va dasturlash (3).pdf",
     "60610500 – Kompyuter injiniringi: “AT-servis”, masofaviy ta’lim shakli («ishchi o‘quv dasturi»), 4-kurs; ichki sahifalari (MKD2706, 7-semestr, 180 soat, 15 M / 21 Lab) asosiysi bilan bir xil ko‘rinadi (tanlab solishtirildi)"),
    (r"D:\Bahtiyor\Saytlar\_fan_dasturlari\Fan dasturlari\4-kurs Kunduzgi\Mikrokontroller va dasturlash.pdf",
     "boshqa dastur: 60610500, kunduzgi, 4-kurs; MOK2706, 8-semestr, 6 kredit, haftasiga 4 soat, 180 soat (30 M / 42 «Tajriba» / 108 MT); jadvaldagi «Fanning nomi» katagida xato bilan «Obyektga yo‘naltirilgan dasturlash tillari» yozilgan; tuzuvchi N.Abdurazakov; 12 TN; 15 ma’ruza (qisqa rejalar, kursiv bandlarsiz: M1 «Mikrokontrollerlarga kirish.» … M15 «Embedded tizimlarni loyihalash.»), 21 laboratoriya (C/C++, STM32 yo‘nalishida), 27 mustaqil (×4 soat); ingliz tilidagi adabiyotlar (Barrett, Mazidi, Boxall …). Kam batafsil bo‘lgani uchun asos qilinmadi"),
]
IZOH = ("Asos skan sifatli, barcha matn o‘qildi, [o‘qilmadi] joylar yo‘q. "
        "2-kurs kunduzgi varianti ham xuddi shunday to‘liq (180 soat, 15 M / 21 Lab, to‘liq rejalar); 4-kurs (2) varianti eng aniq skanligi va boshlang‘ich bilimlar ro‘yxati to‘liqroq (3 ta) bo‘lgani uchun asos qilindi. "
        "Nomuvofiqliklar: muqovada yo‘nalish 60610500 – Kompyuter injiniringi: “AT-servis”, Fan ma’lumotlari jadvalida esa «O‘quv rejadagi tartib raqami 60610100 – 2»; "
        "jadvalda auditoriya mashg‘ulotlari «Ma’ruza 30, Amaliy -, Lab-ya 42», 5-bo‘limda «Laboratoriya mashg‘uloti (L)»; "
        "tuzuvchi lavozimida «kaferasi» (skandagidek, «kafedrasi» o‘rniga); "
        "M12 sarlavhasi va L18 da «Wi Fi» (chiziqchasiz), kichik mavzuda «Wi-Fi»; L2 «LED ni», mustaqil 1–2 da «LEDni»; L17 «EEPROM ga» — skandagidek qoldirildi. "
        "Ma’ruza kichik mavzulari oxiridagi adabiyot havolalari ([1, 3, 5, 6] kabi) oxirgi bandda qoldirildi. "
        "Soatlar mos: 15×2=30 M, 21×2=42 Lab, 18×6=108 MT. "
        "Boshlang‘ich bilimlar: (DAS1110) Dasturlash; (EMBS16MBK) O‘rnatilgan tizimlar; (RTLK2604) Raqamli tuzilmalarni loyihalashga kirish. "
        "«Fanning vazifalari» matni: «talabalarga mikrokontrollerlar va Arduino platformasining tuzilishi hamda ishlash prinsiplarini o‘rgatish; Arduino IDE muhitida dasturlar ishlab chiqish, o‘zgaruvchilar, ma’lumot turlari, operatorlar va funksiyalardan foydalanish ko‘nikmalarini shakllantirish; raqamli va analog kirish-chiqish portlari, ADC, PWM, taymer va uzilishlar bilan ishlashni o‘rgatish; turli sensorlar, aktuatorlar va displeylarni mikrokontrollerga ulash hamda boshqarish usullarini egallatish; UART, SPI va I2C aloqa protokollaridan foydalanish; EEPROM va tashqi xotira bilan ishlash; ESP8266 va ESP32 mikrokontrollerlarining Wi-Fi va Bluetooth imkoniyatlarini o‘zlashtirish; IoT qurilmalarini yaratish va MQTT, Blynk, ThingSpeak kabi bulut platformalari bilan integratsiya qilish; mikrokontroller dasturlarini testlash, xatolarni aniqlash va dasturiy yechimlarni optimallashtirish bo‘yicha amaliy ko‘nikmalarni shakllantirishdan iborat.» "
        "TN1–TN6 «Kasbiy kompetensiyalar», TN7–TN10 «Ko‘nikmalar» sarlavhasi ostida. "
        "Kafedra mudiri: I.A.Ovxunov; taqrizchilar: M.Mirzaaxmedov, F.Nuraliyev; dekan: M.Maxkamov (2026-yil 22-avgust).")

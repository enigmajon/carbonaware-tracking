# carbon-shift: ishni toza vaqtga siljitish tajribasi

[O'zbekcha versiya](README.uz.md)

## Bu nima?

Kompyuter ishlari (zaxira nusxa olish, katta ma'lumotni qayta ishlash) elektr sarflaydi.
Elektr har soatda bir xil toza emas. Ba'zi soatlarda u ko'proq quyosh va shamoldan keladi,
ba'zi soatlarda ko'proq gaz yoki ko'mirdan.

**Savol:** agar ish shu zahoti bajarilishi shart bo'lmasa, uni toza soatga siljitsak,
qancha CO2 chiqmay qoladi?

Birinchi qoida: keraksiz ishni o'chirish. Bu loyiha ikkinchi qoidani sinaydi:
o'chirib bo'lmaydigan ishni toza vaqtga ko'chirish.

## Natijalar (o'zi yangilanadi)

![Grafik](docs/chart.png)

**Grafikni qanday o'qish kerak:**

- Jigarrang chiziq: ishni hoziroq boshlasa, elektr qanchalik "iflos".
- Yashil-ko'k chiziq: ishni eng toza vaqtda boshlasa.
- Ikki chiziq orasidagi bo'sh joy: tejalgan qism. U qancha katta bo'lsa, shuncha yaxshi.
- Chap tomondagi son: bir kilovatt-soat elektr uchun necha gramm CO2 (g CO2 / kWh).
  Son kichik bo'lsa, elektr toza.

Aniq raqamlar (o'rtacha tejash foizi, bir ishga to'g'ri keladigan kilogramm CO2)
`README.md` dagi "Results" bo'limida va `data/results.csv` faylida turadi.

## Qanday ishlaydi?

1. Har 6 soatda GitHub Actions (avtomatik ishga tushirish xizmati) Buyuk Britaniya
   elektr tarmog'ining 48 soatlik prognozini yuklab oladi.
2. Dastur 4 soatlik ish uchun ikki yo'lni solishtiradi:
   hoziroq boshlash yoki keyingi 12 soat ichida eng toza vaqtda boshlash.
3. Natija `data/results.csv` fayliga yoziladi va grafik yangilanadi.

Taxmin qilingan ish: 10 kilovatt quvvat, 4 soat davomiylik.
Bu sonlarni `config.py` faylida o'zgartirsa bo'ladi.

## Cheklovlar (halol aytamiz)

- **Ma'lumot Buyuk Britaniyadan, O'zbekistondan emas.** Bu loyiha hozircha *usulni*
  sinayapti, O'zbekiston raqamlarini emas.
- Tejash prognozga asoslangan. Keyin haqiqiy o'lchov bilan tekshirilmagan.
- 10 kilovatt va 4 soat bu taxmin. Haqiqiy ishlar boshqacha bo'lishi mumkin.
- Faqat kutsa bo'ladigan ishlar uchun foyda bor. Foydalanuvchi so'roviga javob
  beradigan xizmatni kechiktirib bo'lmaydi.
- Ma'lumotni mamlakat ichida saqlash talabi bo'lsa, ishni boshqa davlatga ko'chirib
  bo'lmaydi. Shunda asosiy imkoniyat faqat vaqtni siljitish.

## Keyingi qadam: O'zbekiston

2026-yil yanvar-avgust oylarida O'zbekistonda elektrning taxminan 71% issiqlik
elektrostansiyalaridan, 14,5% quyosh va shamoldan, 9,9% gidroelektrostansiyalardan
kelgan (manba: [Trend](https://www.trend.az/casia/uzbekistan/4231021.html)).
Quyosh va shamol ulushi tez o'smoqda. Quyosh faqat kunduzi ishlagani uchun,
soatlar orasidagi farq katta bo'lishi mumkin.

Bu hozircha **faraz, natija emas.** Tekshirish uchun kerak:

1. O'zbekiston uchun soatlik ma'lumot topish.
2. `src/sources.py` ichida `fetch_uz()` funksiyasini yozish.
3. `config.py` da `SOURCE = "uz"` deb o'zgartirish.

## Fayllar

- `config.py`: sozlamalar (ish quvvati, davomiyligi, kechikish chegarasi)
- `src/sources.py`: ma'lumot manbalari
- `src/scheduler.py`: eng toza vaqtni topadigan qism
- `src/collect.py`: bir marta ishga tushib natijani yozadi
- `src/report.py`: grafik va raqamlarni yangilaydi
- `tests/`: dastur to'g'ri ishlashini tekshiradigan testlar
- `data/results.csv`: barcha natijalar jadvali
- `.github/workflows/log.yml`: avtomatik ishga tushirish jadvali

## Ma'lumot manbasi

Carbon Intensity API, National Energy System Operator (NESO), litsenziya CC BY 4.0:
https://carbonintensity.org.uk/

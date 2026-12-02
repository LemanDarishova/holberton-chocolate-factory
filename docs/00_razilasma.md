# 00 — Razılaşma: B1 qərarları

Repodakı `docs/00_razilasma.md`-yə A1 qərarlarından sonra əlavə olunur. Mənbələr: A1 (qrupun ilkin qərarları), B2 (`03_novbe_rejimi.md`), B5 (ekran qərarları).

## Qərarlar

1. **İş rejimi:** 24/7, 3 növbə × 8 saat: 07:00–15:00, 15:00–23:00, 23:00–07:00 (qrup, 29.11). 5 briqada (A–E): hər biri 3 gün işləyir, 2 gün istirahət edir, təhvil qrafikə görə növbəti briqadaya verilir (B2). A1-dəki “1 növbə” qeydini əvəz edir.
2. **Güc (təklif, qrup təsdiqləməlidir):** A1 №8-ə görə gündə 500 kq bir 8 saatlıq növbədə istehsal olunur, yəni 62,5 kq/saat. 24/7 rejimdə eyni sürətlə gündə **1500 kq** alınır. Əvvəlki 250 kq/saat fərziyyəsi ləğv olunur, çünki gündə 6000 kq edərdi. Təsdiqlənsə, T3 qurğu sayını, T2 kadr sayını bu rəqəmə görə yoxlayır. B5 eskizləri buna uyğundur: bir növbədə 440 kq.
3. **Anbar və qəbul zonaları (B2, qrup qərarı 30.11):** ayrıca anbar işçisi yoxdur. Zonalar yaxın istehsal postuna bağlanır, cavabdeh həmin postun operatorudur:
   - Z01 → qəbul və təmizləmə postu;
   - Z10 və Z20 → komponentləri dozalayan post (dozalama Z04-dədir);
   - Z09 və Z11 → qablaşdırma postu.

   Ona görə bu zonalarda `post_var = bəli`. Bağlantı `06_postlar.csv`-nin `zonalar` sütununa yazılır.
4. **Ehtiyat hissə anbarı (Z12):** gündüz anbardar baxır. Texnik hissəni özü götürür və nasazlıq kartından məxaric edir, anbardar səhər yoxlayır, çünki axşam və gecə anbardar yoxdur (B5, qərar 3).
5. **Süd allergeni (A1 №4, B2):**
   - Süd tozu ayrıca, işarələnmiş Z20-də saxlanır və Z10-dan fiziki ayrılıb.
   - Süd tozunun açıq dozalandığı Z04 və Z05-də `allergen = süd`.
   - Allergen keçidi yalnız gündüz (07:00–15:00) olur, təmizləməni laborant təsdiqləyir (B2).
   - Ardıcıllıq: əvvəl tünd, təmizləmədən sonra südlü və ağ şokolad.
6. **Emulqator (A1 №3, fərziyyə):** günəbaxan lesitini istifadə olunur, allergen deyil, Z10-da saxlanır. Soya lesitini seçilsə, allergen “soya” olur və o da ayrıca saxlanmalıdır.
7. **Kakao yağı (A1 №2):** hazır alınır, presləmə mərhələsi yoxdur.
8. **Mərhələlər (A1 №1):** doqquz mərhələ zonalara bağlanıb (`02_proses_axini.md`). Paxlanın təmizlənməsi və qovurma Z02-dədir. Qəlibləmə və soyutma bir zonadadır (Z07), çünki qəliblər və soyuducu tunel bir xətdir; mərhələ kimi ayrı qalırlar (7 və 8).
9. **Təkrar emal (A1 №7):** qüsurlu plitə Z07 və Z08-dən QA icazəsi ilə, yalnız eyni resept və allergen statusu ilə Z06 temperləməyə qaytarılır. Z09 və Z18-dən geri dönüş yoxdur. Çirklənmiş və izlənməyən məhsul Z17-yə gedir.

## Sahələr: A1 ilə müqayisə

A1 sahələrin fərziyyə olduğunu və sonra dəqiqləşdiriləcəyini deyir (bənd 5–6). B1 onları zonalara görə yenidən bölüb:

| A1 sahəsi | A1, m² | B1 zonası | B1, m² |
|---|---:|---|---:|
| Xammalın qəbulu və yükləmə + kakao paxlası anbarı | 40 + 70 | Z01 qəbul və paxla anbarı + Z18 yükləmə | 100 + 35 |
| Şəkər, süd tozu və kakao yağı anbarı | 70 | Z10 + Z20 süd tozu | 50 + 15 |
| Qablaşdırma materialları anbarı | 40 | Z11 | 45 |
| Təmizləmə və qovurma | 70 | Z02 | 45 |
| Çatlatma və qabığın ayrılması | 50 | Z03 | 40 |
| Üyütmə + resept və konşlama | 50 + 90 | Z04 üyütmə və rafina + Z05 konşlama | 55 + 55 |
| Temperləmə və qəlibləmə + soyutma | 70 + 60 | Z06 temperləmə + Z07 qəlibləmə və soyutma | 35 + 70 |
| Qablaşdırma | 80 | Z08 | 75 |
| Hazır məhsul anbarı | 80 | Z09 | 110 |
| Laboratoriya | 25 | Z13 | 25 |
| Texniki təminat və utilitlər | 35 | Z14 | 40 |
| Soyunma və gigiyena | 35 | Z15 | 45 |
| Ehtiyat hissələri anbarı | 20 | Z12 | 25 |
| Tullantı və kakao qabığı | 25 | Z17 | 25 |
| Ofis və inzibati sahə | 30 | Z16 | 35 |
| — | — | Z19 təmizləmə və sanitariya materialları | 12 |
| **Zonalar** | **940** | | **937** |
| Daxili keçid və logistika | 100 | zona deyil, CSV-də yoxdur | 100 |
| **Ümumi** | **1040** | | **1037** |

- **Üyütmə və konşlama:** rafina və dozalama üyütmə ilə bir zonadadır (Z04), Z05-də yalnız konşlar qalır. İki zona birlikdə 110 m²-dir (A1: 140 m²).
- **Hazır məhsul anbarı:** 110 m² (A1: 80 m²), çünki 24/7 rejimdə gündəlik istehsal üç dəfə artır.
- **Soyunma:** 45 m² (A1: 35 m²), çünki 5 briqada var və növbə dəyişəndə iki briqada eyni vaxtda buradadır.
- **Yeni zonalar:** yükləmə xammal qəbulundan ayrılıb (Z18), təmizləyici vasitələr üçün kilidli otaq var (Z19), süd tozu Z10-un sahəsindən ayrılıb (Z20).
- Qalan fərqlər (məsələn, Z02: 45 m², A1-də 70 m²) fərziyyədir. Hamısı T3-ün qurğu ölçüləri gələndə yoxlanacaq.

## Asılılıqlar

- **T3:** qurğu ölçüləri Z02–Z08-in sahələrini yoxlayır.
- **T2 (C3):** post və kadr sayını gündəlik gücə görə hesablayır.
- **D3:** miqyaslı plan bu zonalardan qurulur, keçidlər orada çəkilir.
- **T4:** `allergen` sütununu `zones` cədvəlinə əlavə edir. Bu sütun tapşırıq xəritəsindəki sxemdə yoxdur, EK10 (zavod planı) onu göstərir.

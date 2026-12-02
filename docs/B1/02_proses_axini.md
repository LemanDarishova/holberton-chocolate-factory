# B1 / T1 — Zavod strukturu: zonalar və proses axını

Mənbələr: A1 (qrupun ilkin qərarları), B2 (növbə rejimi və postlar), B5 (ekran qərarları). Qərarların səbəbləri və A1 ilə sahə müqayisəsi `00_razilasma.md`-dədir.

## Əsas qərarlar

- **Mərhələlər:** A1-in doqquz mərhələsi aşağıdakı cədvəldə zonalara bağlanıb. Qəlibləmə və soyutma bir zonadadır (Z07), amma ayrı mərhələlərdir.
- **Kakao yağı:** hazır alınır, presləmə yoxdur (A1 №2).
- **Məhsullar:** tünd, südlü və ağ şokolad. Ağ şokolad nibs və kakao kütləsindən keçmir: Z10-dan şəkər, kakao yağı və emulqator, Z20-dən süd tozu birbaşa Z04-ə gəlir (A1 №3).
- **Süd allergeni:**
  - Süd tozu ayrıca Z20-də saxlanır, Z10-dan fiziki ayrılıb.
  - Onun açıq dozalandığı Z04 və Z05 `süd` kimi işarələnib.
  - Z06-dan sonra məhsulun süd statusu partiya və etiketlə izlənir.
  - Allergen keçidi yalnız gündüz olur, təmizləməni laborant təsdiqləyir (B2).
- **İş rejimi:** 24/7, 3 növbə × 8 saat (07:00–15:00, 15:00–23:00, 23:00–07:00), 5 briqada A–E (B2).
- **Güc (təklif):**
  - A1 №8: gündə 500 kq bir 8 saatlıq növbədə, yəni 62,5 kq/saat. 24/7 rejimdə eyni sürətlə gündə **1500 kq** olur.
  - Bu, əvvəlki 250 kq/saat fərziyyəsini əvəz edir.
  - Qrup təsdiqləməlidir; sonra T3 qurğu sayını, T2 kadr sayını buna görə yoxlayır.
- **Sahələr:** zonalar 937 m² + keçidlər 100 m² (A1) = **1037 m²** (A1: təxminən 1040 m²).
- **Anbar zonaları:** ayrıca anbar işçisi yoxdur, zonalar yaxın istehsal postuna bağlanır (B2). Bağlantı `06_postlar.csv`-dədir:
  - Z01 → qəbul və təmizləmə postu;
  - Z10 və Z20 → dozalayan post (Z04);
  - Z09 və Z11 → qablaşdırma postu.

  Z12-yə gündüz anbardar baxır; texnik ehtiyat hissəni özü götürür və nasazlıq kartından məxaric edir (B5, qərar 3).

## A1 mərhələsi → B1 zonası

| A1 mərhələ | B1 zona | Qeyd |
|---|---|---|
| 1. Təmizləmə | Z02 | Sıralama xətti və ələk, qovurmadan əvvəl. |
| 2. Qovurma | Z02 | Təmizləmə ilə eyni zona. |
| 3. Çatlatma və qabığın ayrılması | Z03 | Qabıq qapalı qabla Z17-yə gedir. |
| 4. Üyütmə | Z04 | Nibs-dən kakao kütləsi. |
| 5. Reseptin hazırlanması və konşlama | Z04, Z05 | Dozalama və rafina Z04-də (şəkər, kakao yağı, emulqator Z10-dan, süd tozu Z20-dən), konşlama Z05-də. |
| 6. Temperləmə | Z06 | Eyni reseptli qüsurlu plitə bura qaytarıla bilər. |
| 7. Qəliblərə tökmə | Z07 | Qəliblər və soyuducu tunel bir xətdir. |
| 8. Soyutma və qəlibdən çıxarma | Z07 | Qəlibləmə ilə eyni zona. |
| 9. Yoxlama və qablaşdırma | Z08 | Qablaşdırma materialı Z11-dən gəlir. |

Xammal qəbulu və saxlanması Z01, hazır məhsul anbarı Z09, yükləmə Z18-dir; bunlar doqquz mərhələyə əlavə logistika zonalarıdır.

## Zonalar, sahələr və əsaslandırma

Sahələr fərziyyədir (A1 də belə deyir) və T3-ün qurğu ölçüləri gələndə yoxlanacaq.

| Kod | Zona | Sahə m² | Əsaslandırma |
|---|---|---:|---|
| Z01 | Xammal qəbulu və kakao paxlası anbarı | 100 | Qəbul, baxış və paxla ehtiyatı üçün; qəbul postu buradadır. Partiya ehtiyatının ölçüsü T3 ilə yoxlanacaq. |
| Z02 | Paxlanın təmizlənməsi və qovurma | 45 | Sıralama xətti, ələk və qovurma aparatı, operator keçidi ilə. |
| Z03 | Çatlatma və qabığın ayrılması | 40 | Çatladıcı, qabıq ayırıcı və nibs ələyi üçün ilkin sahə; servis məsafəsi T3 ilə yoxlanacaq. |
| Z04 | Üyütmə və rafina | 55 | Üyüdücü, rafinator və resept dozalaması (tərəzi); süd tozu burada açıq dozalanır. |
| Z05 | Konşlama | 55 | Yalnız konşlar və kütlə çənləri; rafina və dozalama Z04-dədir. A1-də “resept və konşlama” 90 m² idi, Z04 + Z05 = 110 m². |
| Z06 | Temperləmə | 35 | Temperləyici və servis keçidi; eyni reseptli qüsurlu plitə də bura qaytarılır. |
| Z07 | Qəlibləmə və soyutma | 70 | Qəlib dövriyyəsi və soyuducu tunel bir xətdir; tunelin ölçüsü T3-dən gələcək. |
| Z08 | Qablaşdırma | 75 | Qablaşdırma avadanlığı, operator və qısa ara ehtiyat; xətt sürəti T3 ilə yoxlanacaq. |
| Z09 | Hazır məhsul anbarı | 110 | Gündə 1500 kq üçün partiya ehtiyatı və FEFO/FIFO keçidi. Ayrıca işçi yoxdur, qablaşdırma postu cavabdehdir. |
| Z10 | Şəkər və kakao yağı anbarı | 50 | Əvvəlki Z10-un 65 m²-sindən 15 m² Z20-yə ayrıldı. Emulqator da burada saxlanır. Dozalayan post cavabdehdir. |
| Z11 | Qablaşdırma materialı anbarı | 45 | Rulon, karton və etiket ehtiyatı, quru saxlama. Qablaşdırma postu cavabdehdir. |
| Z12 | Ehtiyat hissə anbarı | 25 | Kiçik ehtiyat hissə anbarı (A1: 20 m²). Gündüz anbardar baxır, texnik hissəni özü götürür (B5, qərar 3). |
| Z13 | Laboratoriya | 25 | Nümunə hazırlama və analiz üçün; cihazların siyahısı sonra dəqiqləşəcək. |
| Z14 | Utilitlər otağı | 40 | İsti su, soyuducu, sıxılmış hava və elektrik qurğuları; yüklər hələ hesablanmayıb. |
| Z15 | Soyunma və gigiyena | 45 | Gigiyena baryeri və geyim dəyişmə; 5 briqada var, növbə dəyişəndə iki briqada eyni vaxtda buradadır. |
| Z16 | Ofis və idarəetmə otağı | 35 | İstehsal planı və sənədləşmə üçün kiçik ofis. |
| Z17 | Qabıq və tullantı sahəsi | 25 | Qabıq və uyğunsuz material qapalı saxlanır və təmiz axından kənar çıxarılır. |
| Z18 | Yükləmə | 35 | Bir yükləmə qapısı və palet manevri üçün; xammal qəbulundan ayrıdır. |
| Z19 | Təmizləmə və sanitariya materialları otağı | 12 | Təmizləyici vasitələr qidadan və qablaşdırmadan ayrı, kilidli saxlanır. |
| Z20 | Süd tozu anbarı — ALLERGEN: SÜD | 15 | Süd tozu qapalı, işarələnmiş, Z10-dan fiziki ayrı saxlanır. Dozalayan post cavabdehdir. |

**Cəmi:** zonalar 937 m² + keçidlər 100 m² = 1037 m² (A1: təxminən 1040 m²).

## Gigiyena və allergen

`gigiyena_sinfi` yalnız bu dəyərlərdən istifadə edir: `xam`, `təmiz`, `ümumi`, `tullantı`.

- Z01 və Z02 xamdır, çünki paxla qovrulana qədər açıqdır.
- Z03–Z08 və laboratoriya təmizdir.
- Anbarlar (Z09, Z10, Z11, Z20) və köməkçi otaqlar ümumidir.
- Z17 tullantıdır.

Bu ilkin bölgüdür, HACCP planında yoxlanmalıdır.

`allergen` sütununda süd tozu saxlanan və açıq dozalanan zonalar `süd` kimi göstərilib: Z20, Z04, Z05. Z06–Z09-da da südlü məhsul ola bilər, amma orada allergen partiya və etiketlə izlənir.

## Əsas proses axını

**Paxla:** Z01 qəbul və anbar → Z02 təmizləmə (sıralama xətti, ələk) və qovurma → Z03 çatlatma, qabıq ayırma, nibs → Z04 üyütmə, dozalama, rafina → Z05 konşlama → Z06 temperləmə → Z07 qəlibləmə və soyutma → Z08 qablaşdırma → Z09 hazır məhsul anbarı → Z18 yükləmə.

**Ağ şokolad:** Z10-dan kakao yağı, şəkər, emulqator və Z20-dən süd tozu → Z04 dozalama və rafina (nibs və kakao kütləsi mərhələsindən keçmir) → Z05 → Z06 → Z07 → Z08 → Z09 → Z18.

**Təkrar emal:** qüsurlu plitə Z07 və Z08-dən QA icazəsi ilə, yalnız eyni resept və allergen statusu ilə Z06 temperləməyə qaytarılır. Çirklənmiş, yerə düşmüş və izlənməyən məhsul geri emal olunmur, Z17-yə gedir. Z09 və Z18-dən təkrar emal yoxdur.

**Köməkçi axınlar:**
- Z03-ün qabığı qapalı qabla Z17-yə gedir.
- Z10 və Z20-dən resept komponentləri Z04-ə gəlir.
- Z11-dən qablaşdırma materialı Z08-ə gəlir.
- İşçilər Z15 gigiyena baryerindən istehsala keçir.
- Təmizləyici vasitələr Z19-da ayrıca saxlanır.

## Plan

`02_plan_eskiz.png` U formalı blok plandır, B5-dəki EK10 eskizi ilə eyni düzümdədir.

- Rəng gigiyena sinfini göstərir.
- Blokların sahəsi m²-yə təxminən mütənasibdir; ən kiçik zonalar oxunsun deyə böyüdülüb.
- Bu, ölçülü tikinti çertyoju deyil: miqyaslı plan və keçidlər D3-də çəkilir.

```text
Əsas axın (U):   Z01 → Z02 → Z03 → Z04 → Z05
                                          ↓
                 Z18 ← Z09 ← Z08 ← Z07 ← Z06
Təkrar emal:     Z07, Z08 - - → Z06 (yalnız eyni resept)
Komponentlər:    Z10 (şəkər, kakao yağı, emulqator) → Z04;  Z20 (süd tozu) → Z04
Qablaşdırma:     Z11 → Z08
Tullantı:        Z03 qabıq → Z17
İşçilər:         Z15 soyunma, gigiyena → istehsal
Dəstək:          Z12 ehtiyat hissə · Z13 laboratoriya · Z14 utilitlər · Z16 ofis · Z19 sanitariya
```

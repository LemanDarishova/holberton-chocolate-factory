# 08. Kadr hesabı və növbə rejimini əsaslandırma (C3)

## 1. İlkin verilənlər və mənbələr
- **Növbə operator postları (`06_postlar.csv`):**
  - `P01` (Qəbul, təmizləmə və qovurma postu): **1** `OPER`
  - `P02` (Çatlatma və qabığın ayrılması postu): **1** `OPER`
  - `P03` (Dozalama, üyütmə və rafina postu): **1** `OPER`
  - `P04` (Konşlama postu): **1** `OPER`
  - `P05` (Temperləmə və qəlibləmə postu): **1** `OPER`
  - `P06` (Qablaşdırma postu): **2** `OPER` (1 nəfər bükücü/qutulama/konveyer, 1 nəfər palet/Z09/Z11)
  - **Postlar üzrə cəmi operator (1 növbədə):** `1 + 1 + 1 + 1 + 1 + 2 = 7 nəfər` (`OPER`) *(mənbə: `06_postlar.csv`, hesabladıq)*
- **Gündüz postu (`06_postlar.csv`):**
  - `P07` (Ehtiyat hissə anbarı postu, `Z12`, yalnız `07:00–15:00`): **1** `ANBARDAR`. P07 qeydinə əsasən 3 növbəlik hər-növbədə-operator qaydası şamil edilmir; gündüz heyəti kimi ayrıca hesablanır.
- **Növbə rejimi (fərziyyə, B2/A1 ilə dəqiqləşdirilməlidir):**
  - Fasiləsiz **24/7** iş rejimi, **3 növbə × 8 saat** (Növbə 1: `07:00–15:00`, Növbə 2: `15:00–23:00`, Növbə 3: `23:00–07:00`). Səbəb: konşlama və istilik/soyutma proseslərinin dayanmadan idarə olunması (`fərziyyə`).

---

## 2. Addım-addım kadr hesabı

### Addım 1: Bir növbədə lazım olan adam sayı
- Postlardakı proses operatorları (`OPER`): **7 nəfər** *(mənbə: `06_postlar.csv`, hesabladıq)*
- Növbə rəisi (`NOV_REIS`): **1 nəfər / növbə** *(`fərziyyə` — növbə təhvili və açıq məsələlərə nəzarət üçün)*
- Növbəli texniki heyət (`MEXANIK`, `ELEKTRIK`, `AVTOMAT`): **2 nəfər / növbə** (məsələn, 1 mexanik + 1 elektrik/avtomatika; `fərziyyə` — komanda ilə dəqiqləşdirilməlidir)
- **Bir növbədə cəmi heyət:**
  `7 + 1 + 2 = 10 nəfər / növbə` *(hesabladıq; operatorlar ayrıca 7 nəfərdir)*

### Addım 2: Briqada sayı və Əmək Məcəlləsi norması
- Həftəlik ümumi iş fondu (24/7): `24 saat × 7 gün = 168 saat/həftə` *(hesabladıq)*
- Azərbaycan Respublikası Əmək Məcəlləsinə (maddə 89 və 95) əsasən normal həftəlik iş vaxtı **40 saat/həftə** təşkil edir (növbəli işdə cəmlənmiş iş vaxtı uçotu tətbiq edilməklə orta həftəlik norma 40 saatdan çox olmamalıdır).
- Tələb olunan minimal briqada sayı:
  `168 / 40 = 4.2` → yuxarı yuvarlaqlaşdırıldıqda **5 briqada** (`A`, `B`, `C`, `D`, `E`) *(hesabladıq)*
- **5 briqada ilə iş saatının yoxlanışı:**
  - Hər briqada 5 günlük dövrdə 3 növbə işləyir (`3 × 8 = 24 saat`) və 2 gün istirahət edir (klassik 5-briqadalı fasiləsiz dövr: məsələn, 2 gündüz, 2 axşam, 2 gecə + 4 gün istirahət = 10 günlük dövr üzrə `6 × 8 = 48 saat / 10 gün = 4.8 saat/gün = 33.6 saat/həftə`).
  - Orta həftəlik yük **33.6 saat** olur ki, bu da **40 saat/həftə** qanunvericilik normasından aşağıdır və məzuniyyət/əvəzləmə üçün təhlükəsiz ehtiyat yaradır *(hesabladıq)*.

### Addım 3: Növbəli heyət
- **Yalnız növbəli operatorlar (`OPER`):** `7 × 5 = 35 nəfər` *(hesabladıq)*
- **Bütün növbəli heyət (`OPER` + `NOV_REIS` + texniklər):** `10 × 5 = 50 nəfər` *(hesabladıq)*

### Addım 4: Ehtiyat kadr (məzuniyyət, xəstəlik, təlim)
- Ehtiyat əmsalı: **15%** *(`fərziyyə` — xəstəlik, məzuniyyət və təlim boşluqlarını örtmək üçün)*
- **Operatorlar üzrə ehtiyat:** `35 × 0.15 = 5.25` → **6 nəfər** *(hesabladıq)*
- **Ümumi növbəli heyət üzrə ehtiyat:** `50 × 0.15 = 7.5` → **8 nəfər** *(hesabladıq)*

### Addım 5: Gündüz heyəti
- Anbardar (`ANBARDAR`, `P07`, `07:00–15:00`): **1 nəfər** *(mənbə: `06_postlar.csv`)*
- Digər gündüz vəzifələri (`BAS_MUH`, `LABORANT`, `ADMIN` və s.): komanda `03_vezifeler.csv` üzrə təsdiqlədikdən sonra əlavə edilir (`fərziyyə`).

### Addım 6: Yekun cəm
- **Yalnız proses operatorları (`OPER` + 15% ehtiyat):** `35 + 6 = 41 nəfər` *(hesabladıq)*
- **Növbəli heyət + ehtiyat + gündüz anbardarı (`P07`):** `50 + 8 + 1 = 59 nəfər` *(hesabladıq; digər gündüz ştatları `03_vezifeler.csv` yekunlaşdıqda əlavə olunacaq)*
```[cite: 1]

---

### 1 aylıq növbə qrafiki (30 gün, 5 briqada: `A`, `B`, `C`, `D`, `E`)

Aşağıdakı cədvəl **1–30-cu günləri** fasiləsiz örtür: hər gün **3 növbənin** (`N1: 07:00–15:00`, `N2: 15:00–23:00`, `N3: 23:00–07:00`) hər birində **1 briqada** işləyir (`A → B → C → D → E` dövri sürüşmə ilə). Beləliklə, hər 5 gündən bir hər briqada bütün 3 növbəni tamamlayır və hər gün **2 briqada** istirahət/ehtiyatda qalır (`fərziyyə` — B2-də seçilən konkret rotasiya sxeminə uyğunlaşdırıla bilər)[cite: 1].

| Gün | Növbə 1 (`07:00–15:00`) | Növbə 2 (`15:00–23:00`) | Növbə 3 (`23:00–07:00`) | İstirahət / Ehtiyat |
| :--- | :---: | :---: | :---: | :---: |
| **Gün 01** | A | B | C | D, E |
| **Gün 02** | E | A | B | C, D |
| **Gün 03** | D | E | A | B, C |
| **Gün 04** | C | D | E | A, B |
| **Gün 05** | B | C | D | E, A |
| **Gün 06** | A | B | C | D, E |
| **Gün 07** | E | A | B | C, D |
| **Gün 08** | D | E | A | B, C |
| **Gün 09** | C | D | E | A, B |
| **Gün 10** | B | C | D | E, A |
| **Gün 11** | A | B | C | D, E |
| **Gün 12** | E | A | B | C, D |
| **Gün 13** | D | E | A | B, C |
| **Gün 14** | C | D | E | A, B |
| **Gün 15** | B | C | D | E, A |
| **Gün 16** | A | B | C | D, E |
| **Gün 17** | E | A | B | C, D |
| **Gün 18** | D | E | A | B, C |
| **Gün 19** | C | D | E | A, B |
| **Gün 20** | B | C | D | E, A |
| **Gün 21** | A | B | C | D, E |
| **Gün 22** | E | A | B | C, D |
| **Gün 23** | D | E | A | B, C |
| **Gün 24** | C | D | E | A, B |
| **Gün 25** | B | C | D | E, A |
| **Gün 26** | A | B | C | D, E |
| **Gün 27** | E | A | B | C, D |
| **Gün 28** | D | E | A | B, C |
| **Gün 29** | C | D | E | A, B |
| **Gün 30** | B | C | D | E, A |

*(Qeyd: Ay **31 gün** olarsa, **Gün 31** üçün `A | B | C` sətrini əlavə etməklə ay boşluqsuz tamamlanır.)*[cite: 1]

Qrupunuzun `03_vezifeler.csv` faylında növbəli texniklərin və gündüz ştatlarının (məsələn, laborant, baş mühəndis) yekun siyahısı hazırdırmı, yoxsa onları da bu hesabata ayrıca sətir kimi əlavə edək?

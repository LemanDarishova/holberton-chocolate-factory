# Şokolad zavodu platforması

Holberton Chocolate Factory layihəsinin Flask skeleti. `flask run` ilə ana səhifə açılır.

## Qovluqlar

- `app/` — Flask tətbiqi, şablonlar və statik fayllar
- `docs/` — sənədləşmə
- `data/` — məlumat faylları (sonrakı tapşırıqlar üçün)

## Tələblər

- Python 3.10+
- pip

## İşə salma

Hər tələbə öz noutbukunda aşağıdakı addımları yoxlayır.

### 1. Repozu klonlayın

```bash
git clone https://github.com/LemanDarishova/holberton-chocolate-factory.git
cd holberton-chocolate-factory
```

### 2. Virtual mühit yaradın və asılılıqları quraşdırın

**Windows (PowerShell):**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Tətbiqi işə salın

Layihə kökündə:

```bash
flask run
```

Brauzerdə açın: [http://127.0.0.1:5000](http://127.0.0.1:5000)

Gözlənilən nəticə: **Şokolad zavodu platforması** səhifəsi açılır.

`flask run` işləməsə, tətbiqi əl ilə göstərin:

```bash
flask --app app run
```

Windows PowerShell-də əlavə olaraq:

```powershell
$env:FLASK_APP = "app"
flask run
```

## Asılılıqlar

`requirements.txt`: Flask, Flask-Login, python-dotenv.

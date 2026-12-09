"""F1 · AI: oxşar nasazlıq axtarışı.

scikit-learn TfidfVectorizer + cosine_similarity istifadə edərək
geçmiş bağlı nasazlıqlardan ən oxşar 3-ünü tapır.

Məhdudiyyətlər:
- Yalnız bağlanmış (status='baglandi') nasazlıqlar namizəd ola bilər.
- Sorğulanan nasazlıq özü nəticələrdən çıxarılır.
- Oxşarlıq balı 0–1 arasında olmalıdır.
- Sıfır oxşarlığa malik əlaqəsiz nəticələr qaytarılmur.
- Nəticələr oxşarlığa görə azalan, sonra ID artan sıra ilə (deterministik).
- 3-dən az uyğun nasazlıq varsa, mövcud nəticələr qaytarılır.
- Boş məlumat bazasında xəta yaranmasın.
- Azərbaycan dilində Unicode mətn düzgün emal edilir.
- Heç bir xarici AI API, internet və API açarı tələb olunmur.

Qeyd: scikit-learn lazy import edilir. Modul scikit-learn olmadan da
 yüklenə bilər; ``find_similar_faults`` çağırıldığında scikit-learn
 tələb olunur.
"""

from __future__ import annotations

import re


def _lazy_import_sklearn():
    """scikit-learn modüllerini lazy şəkildə yükləyir."""
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        return TfidfVectorizer, cosine_similarity
    except ImportError as exc:
        raise ImportError(
            "scikit-learn tapılmadı. F1 AI modulu üçün "
            "scikit-learn>=1.3.0 quraşdırılmalıdır. "
            "requirements.txt-də squir_html_directory). "
            "Xəta: " + str(exc)
        ) from exc


def _normalize_text(text: str) -> str:
    """TF-IDF öncə mətni normalize eder.

    - [E7-NUMUNE] markerini təmizlə.
    - (#1), (#2) kimi nümunə sıra nömrələrini təmizlə.
    - Azərbaycan hərflərini qoru.
    - Orijinal DB məlumatını və API cavabını dəyişmür.
    """
    if not text:
        return ""
    # [E7-NUMUNE] markerini sil
    text = text.replace("[E7-NUMUNE]", "")
    # (#1), (#2) və s. sıra nömrələrini sil
    text = re.sub(r"\(\d+\)", "", text)
    # Fazlası boşluqları bir boşluğa çevir
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _build_corpus(faults: list[dict]) -> tuple[list[str], list[int]]:
    """Nasazlıq siyahısından mətin korpusunu və ID siyahısını hazırlayır.

    Hər nasazlıq üçün təsvir və qurğu tipi birləşdirilərek bir mətin yaradılır.
    """
    texts: list[str] = []
    ids: list[int] = []
    for f in faults:
        description = _normalize_text(f.get("description") or "")
        equipment_type = _normalize_text(f.get("equipment_type") or "")
        text = (description + " " + equipment_type).strip()
        texts.append(text)
        ids.append(f["id"])
    return texts, ids


def find_similar_faults(
    query_fault: dict,
    candidate_faults: list[dict],
    max_results: int = 3,
) -> list[dict]:
    """query_fault-ə ən oxşar candidate_faults-lardan max_results ədədə tapır.

    Parametrlər:
        query_fault: Sorğulanan nasazlığın pública görünüşi.
        candidate_faults: Namizəd bağlı nasazlıqların siyahısı.
        max_results: Maksimum nəticə sayı (default 3).

    Qaytarır:
        Oxşarlıq sırası ilə sıralanmış sözlük siyahısı. Hər element candidate
        faultun sahələrinə əlavə ``similarity`` (float, 0–1) sahəsini ehtiva edir.
    """
    TfidfVectorizer, cosine_similarity = _lazy_import_sklearn()

    query_id = query_fault["id"]

    # Sorğulanan nasazlığı candidate-lardan çıxar
    candidates = [f for f in candidate_faults if f["id"] != query_id]

    if not candidates:
        return []

    # Bütün mətinlər boşdursa heç bir nəticə yoxdur
    all_faults = [query_fault] + candidates
    texts, _ids = _build_corpus(all_faults)

    if not any(t.strip() for t in texts):
        return []

    try:
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(texts)
    except ValueError:
        # Heç bir term tapılmadıqda (bütün mətinlər boşdursa)
        return []

    # İlk vektor sorğulanan nasazlıq, geri kalanları candidate-lar
    query_vector = tfidf_matrix[0:1]
    candidate_vectors = tfidf_matrix[1:]

    similarities = cosine_similarity(query_vector, candidate_vectors)[0]

    # Nəticələri birləşdir və filtrlə (similarity > 0)
    results: list[dict] = []
    for i, candidate in enumerate(candidates):
        sim = float(similarities[i])
        if sim > 0:
            item = dict(candidate)
            item["similarity"] = round(sim, 4)
            results.append(item)

    # Sıralama: similarity azalan, sonra ID artan (deterministik)
    results.sort(key=lambda r: (-r["similarity"], r["id"]))

    return results[:max_results]

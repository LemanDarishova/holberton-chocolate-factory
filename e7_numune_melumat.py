#!/usr/bin/env python
"""E7 — 1 həftəlik nümunə məlumat (növbələr, 18 nasazlıq / 16 bağlı, anbar hərəkətləri)."""

from __future__ import annotations

import os
import sys
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

from app.models import DB_YOLU, connect, create_schema

BAKU_TZ = timezone(timedelta(hours=4))
TAG_MARKER = "[E7-NUMUNE]"


def _iso(days_ago: int, hour: int = 8, minute: int = 0) -> str:
    now = datetime.now(BAKU_TZ).replace(hour=hour, minute=minute, second=0, microsecond=0)
    return (now - timedelta(days=days_ago)).isoformat()


def _pick_rows(conn: sqlite3.Connection, sql: str) -> list[sqlite3.Row]:
    return conn.execute(sql).fetchall()


def seed_e7(db_path: Path) -> dict[str, int]:
    conn = connect(db_path)
    try:
        create_schema(conn)
        conn.execute("BEGIN IMMEDIATE")

        e7_fault_ids = [
            r["id"]
            for r in conn.execute("SELECT id FROM faults WHERE tesvir LIKE ?", (f"{TAG_MARKER}%",))
        ]
        if e7_fault_ids:
            q = ",".join("?" for _ in e7_fault_ids)
            conn.execute(f"DELETE FROM stock_moves WHERE nasazliq_id IN ({q})", e7_fault_ids)
            conn.execute(f"DELETE FROM faults WHERE id IN ({q})", e7_fault_ids)

        conn.execute("DELETE FROM stock_moves WHERE qeyd LIKE ?", (f"{TAG_MARKER}%",))
        conn.execute(
            "DELETE FROM shifts WHERE id IN (SELECT shift_id FROM work_logs WHERE qeyd LIKE ?)",
            (f"{TAG_MARKER}%",),
        )

        users_by_role: dict[str, list[int]] = {}
        all_user_ids: list[int] = []
        for r in conn.execute("SELECT id, vezife_kodu FROM users WHERE active = 1 ORDER BY id"):
            all_user_ids.append(r["id"])
            users_by_role.setdefault(r["vezife_kodu"], []).append(r["id"])

        if not all_user_ids:
            raise RuntimeError("Bazada aktiv istifadəçi yoxdur. Əvvəlcə `py seed.py` işlədin.")

        reis_ids = users_by_role.get("NOV_REIS") or all_user_ids
        oper_ids = users_by_role.get("OPER") or all_user_ids
        tech_ids = (
            (users_by_role.get("MEXANIK") or [])
            + (users_by_role.get("ELEKTRIK") or [])
            + (users_by_role.get("AVTOMAT") or [])
            or all_user_ids
        )

        equipment_rows = _pick_rows(conn, "SELECT tag, zona_kodu FROM equipment ORDER BY tag")
        if not equipment_rows:
            raise RuntimeError("Bazada qurğu yoxdur. Əvvəlcə `py seed.py` işlədin.")

        comp_rows = _pick_rows(conn, "SELECT tag, qurgu_tag, kateqoriya FROM components ORDER BY tag")
        comps_by_eq: dict[str, list[sqlite3.Row]] = {}
        for c in comp_rows:
            comps_by_eq.setdefault(c["qurgu_tag"], []).append(c)

        ft_rows = _pick_rows(conn, "SELECT kod, kateqoriya, ad, kime_oturulur FROM fault_types ORDER BY kod")
        if not ft_rows:
            raise RuntimeError("Bazada nasazlıq növü (fault_types) yoxdur.")
        ft_by_cat: dict[str, list[sqlite3.Row]] = {}
        for ft in ft_rows:
            ft_by_cat.setdefault(ft["kateqoriya"], []).append(ft)

        spare_rows = _pick_rows(conn, "SELECT kod FROM spare_parts ORDER BY kod")

        brigades = ["A", "B", "C", "D", "E"]
        shift_ids: list[int] = []
        for idx in range(14):
            day_offset = 6 - (idx // 2)
            slot = idx % 2
            start_h = 7 if slot == 0 else 15
            end_h = 15 if slot == 0 else 23
            briqada = brigades[idx % len(brigades)]
            reis_id = reis_ids[idx % len(reis_ids)]
            cur = conn.execute(
                """
                INSERT INTO shifts (briqada, novbe_reisi_id, baslama, bitme, status)
                VALUES (?, ?, ?, ?, 'bagli')
                """,
                (briqada, reis_id, _iso(day_offset, start_h, 0), _iso(day_offset, end_h, 0)),
            )
            shift_ids.append(cur.lastrowid)

        repeat_eq = equipment_rows[0]["tag"]
        second_eq = equipment_rows[min(1, len(equipment_rows) - 1)]["tag"]

        fault_specs = [
            (repeat_eq, "baglandi", 1, 18, "Qızdırıcı/mühərrik qızması", "Termo-kontakt və sensor yoxlanıldı, soyutma bərpa edildi"),
            (repeat_eq, "baglandi", 1, 25, "Qızdırıcı/mühərrik qızması və dayanma", "Yük artımı aradan qaldırıldı, nominal rejim bərpa olundu"),
            (repeat_eq, "baglandi", 0, 12, "Kəmər/ötürmə sürüşməsi və səs", "Dartılma tənzimləndi, rulman/ötürmə yoxlanıldı"),
            (repeat_eq, "baglandi", 1, 30, "Qızdırıcı/mühərrik qızması və səs", "Əlaqə sıxacları bərkidildi, sınaq işə salınması edildi"),
            (second_eq, "baglandi", 1, 20, "Təzyiq/axın dalğalanması", "Klapan/nasos xətti təmizləndi, təzyiq normaya qaytarıldı"),
            (second_eq, "baglandi", 0, 10, "Sensor siqnalının kəsilməsi", "Kabel birləşməsi bərpa edildi, kalibrləmə yoxlanıldı"),
            (second_eq, "baglandi", 1, 35, "Təzyiq/axın dalğalanması və dayanma", "Kipləyici dəyişdirildi, sızma yoxlanıldı"),
        ]

        extra_specs = [
            ("baglandi", 1, 22, "Mühərrik işə düşmür", "Qoruyucu və kontakt qrupu bərpa edildi"),
            ("baglandi", 0, 8, "Temperatur göstəricisi gecikir", "Sensor mövqeyi düzəldildi"),
            ("baglandi", 1, 40, "Konveyer dayanması", "Reduktor yağı əlavə edildi, mexanizm yoxlandı"),
            ("baglandi", 0, 14, "Vibrasiya artması", "Bərkitmə boltları çəkildi"),
            ("baglandi", 1, 16, "Hava təzyiqinin düşməsi", "Pnevmatik xəttdə sızma aradan qaldırıldı"),
            ("baglandi", 0, 9, "Siqnal xətası", "İdarəetmə dövrəsi sıfırlandı"),
            ("baglandi", 1, 28, "Yükləmə mexanizmi ilişməsi", "Yol təmizləndi, hərəkət bərpa edildi"),
            ("baglandi", 0, 11, "Dozaj qeyri-dəqiqliyi", "Tənzimləmə kalibrləndi"),
            ("baglandi", 1, 19, "İstilik itkisi", "İzolyasiya və qapaq bağlanması yoxlandı"),
            ("icrada", 1, None, None, None),
            ("aciq", 1, None, None, None),
        ]

        created_fault_ids: list[int] = []
        all_items: list[tuple[str, str, int, int | None, str | None, str | None]] = []

        for eq_tag, st, dt, dt_min, cause, work in fault_specs:
            all_items.append((eq_tag, st, dt, dt_min, cause, work))

        for idx, (st, dt, dt_min, cause, work) in enumerate(extra_specs):
            eq_tag = equipment_rows[idx % len(equipment_rows)]["tag"]
            all_items.append((eq_tag, st, dt, dt_min, cause, work))

        for idx, (eq_tag, st, dt, dt_min, cause, work) in enumerate(all_items):
            eq_comps = comps_by_eq.get(eq_tag) or []
            comp_row = eq_comps[idx % len(eq_comps)] if eq_comps else None
            comp_tag = comp_row["tag"] if comp_row else None

            if comp_row and comp_row["kateqoriya"] in ft_by_cat:
                ft_row = ft_by_cat[comp_row["kateqoriya"]][idx % len(ft_by_cat[comp_row["kateqoriya"]])]
            else:
                ft_row = ft_rows[idx % len(ft_rows)]

            acan_id = oper_ids[idx % len(oper_ids)]
            texnik_id = None if st == "aciq" else tech_ids[idx % len(tech_ids)]
            day_ago = 6 - (idx % 7)
            opened_at = _iso(day_ago, 9 + (idx % 8), 10)
            closed_at = _iso(day_ago, 10 + (idx % 8), 45) if st == "baglandi" else None
            tesvir = f"{TAG_MARKER} {eq_tag} ({ft_row['kod']}) - {ft_row['ad']} (#{idx + 1})"

            cur = conn.execute(
                """
                INSERT INTO faults
                    (komponent_tag, qurgu_tag, nov_kodu, tesvir, acan_id, texnik_id,
                     status, dayanma, dayanma_deq, sebeb, gorulen_is, acilma, baglanma)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    comp_tag,
                    eq_tag,
                    ft_row["kod"],
                    tesvir,
                    acan_id,
                    texnik_id,
                    st,
                    dt,
                    dt_min,
                    cause,
                    work,
                    opened_at,
                    closed_at,
                ),
            )
            created_fault_ids.append(cur.lastrowid)

        move_count = 0
        if spare_rows:
            for idx in range(8):
                sp_code = spare_rows[idx % len(spare_rows)]["kod"]
                fault_id = created_fault_ids[idx % len(created_fault_ids)]
                user_id = tech_ids[idx % len(tech_ids)]
                day_ago = 6 - (idx % 7)
                if idx < 5:
                    conn.execute(
                        """
                        INSERT INTO stock_moves
                            (ehtiyat_hisse_kodu, miqdar, nov, nasazliq_id, user_id, vaxt, qeyd)
                        VALUES (?, ?, 'mexaric', ?, ?, ?, ?)
                        """,
                        (
                            sp_code,
                            -1,
                            fault_id,
                            user_id,
                            _iso(day_ago, 10, 20),
                            f"{TAG_MARKER} Nasazliq #{fault_id} ucun ehtiyat hisse mexarici",
                        ),
                    )
                else:
                    conn.execute(
                        """
                        INSERT INTO stock_moves
                            (ehtiyat_hisse_kodu, miqdar, nov, nasazliq_id, user_id, vaxt, qeyd)
                        VALUES (?, ?, 'medaxil', NULL, ?, ?, ?)
                        """,
                        (
                            sp_code,
                            3,
                            user_id,
                            _iso(day_ago, 14, 0),
                            f"{TAG_MARKER} Anbara medaxil",
                        ),
                    )
                move_count += 1

        conn.commit()

        closed_faults = conn.execute(
            "SELECT COUNT(*) FROM faults WHERE status = 'baglandi'"
        ).fetchone()[0]
        total_faults = conn.execute("SELECT COUNT(*) FROM faults").fetchone()[0]

        return {
            "shifts_added": len(shift_ids),
            "faults_added": len(created_fault_ids),
            "total_faults": total_faults,
            "closed_faults": closed_faults,
            "stock_moves_added": move_count,
        }
    except Exception:
        if conn.in_transaction:
            conn.rollback()
        raise
    finally:
        conn.close()


def _stdout_safe() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(errors="replace")
            except Exception:
                continue


def main() -> int:
    _stdout_safe()
    db_path = Path(os.environ.get("ZAVOD_DB") or DB_YOLU)
    stats = seed_e7(db_path)
    print("E7 nümunə məlumat əlavə edildi:", stats)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

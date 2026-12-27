"""Çizelge hesap kuralları. Streamlit'ten bağımsız, saf Python."""
from datetime import date, timedelta

SEQ = {
    "MEYDANCI": ["HAFTA TATİLİ", "VARDİYA", "VARDİYA ÇIKIŞI", "VARDİYA", "VARDİYA ÇIKIŞI", "VARDİYA", "VARDİYA ÇIKIŞI"],
    "JOKER 5": ["HAFTA İZNİ", "GÜNDÜZ", "GÜNDÜZ", "GÜNDÜZ", "GÜNDÜZ", "GÜNDÜZ", "VARDİYA ÇIKIŞI"],
    "ROTASYON 6": ["GÜNDÜZ", "GÜNDÜZ", "GECE", "GECE", "VARDİYA ÇIKIŞI", "HAFTA İZNİ"],
}
# Rotasyon ve Joker için çapa gününün konumu (1'den başlar)
START_ROT = {"1.GÜNDÜZ": 1, "2.GÜNDÜZ": 2, "1.GECE": 3, "2.GECE": 4, "VARDİYA ÇIKIŞI": 5, "HAFTA İZNİ": 6}
START_JOK = {"HAFTA İZNİ": 1, "1.GÜNDÜZ": 2, "2.GÜNDÜZ": 3, "3.GÜNDÜZ": 4, "4.GÜNDÜZ": 5, "5.GÜNDÜZ": 6, "VARDİYA ÇIKIŞI": 7}


def shift_on(durum, anchor, start_label, d):
    """Döngüdeki günün durumu. Çapadan önce None döner."""
    if durum not in SEQ or anchor is None or d < anchor:
        return None
    seq = SEQ[durum]
    if durum == "MEYDANCI":
        start = 1
    elif durum == "JOKER 5":
        start = START_JOK.get(start_label, 1)
    else:
        start = START_ROT.get(start_label, 0)
        if start == 0:
            return None
    return seq[((start - 1) + (d - anchor).days) % len(seq)]


def isbasi(leave_end):
    """İzin bitişinden sonraki gün."""
    return leave_end + timedelta(days=1)


def izinli(leaves, name, d):
    return any(l["ad_soyad"] == name and l["baslangic"] <= d <= l["bitis"] for l in leaves)


def kimin_yerine(leaves, people_by_name, gemi, vardiya, d, shift_fn):
    """O gün, o gemi ve vardiyaya uygun izinli sabitçiler.
    shift_fn(name, d) -> kişinin o günkü vardiyası. MESAİ ise vardiya kontrolü yapılmaz."""
    out = []
    for l in leaves:
        if not (l["baslangic"] <= d <= l["bitis"]):
            continue
        if l.get("yerine"):
            continue
        p = people_by_name.get(l["ad_soyad"])
        if not p or p.get("statu") != "SABİT" or p.get("gemi") != gemi:
            continue
        if vardiya != "MESAİ" and shift_fn(l["ad_soyad"], d) != vardiya:
            continue
        out.append(l["ad_soyad"])
    return sorted(set(out))


def havuz_durumu(assignments, leaves, pool_names, d, shift_fn):
    """Havuzdaki her kişinin o günkü durumu: İZİN / ATANDI / vardiya / None."""
    assigned = {a["kisi"] for a in assignments if a["tarih"] == d}
    result = {}
    for n in pool_names:
        if izinli(leaves, n, d):
            result[n] = "İZİN"
        elif n in assigned:
            result[n] = "ATANDI"
        else:
            result[n] = shift_fn(n, d)
    return result


def cakisma_var(assignments, kisi, d):
    """Aynı kişiye aynı gün ikinci atama mı?"""
    return sum(1 for a in assignments if a["kisi"] == kisi and a["tarih"] == d) > 0

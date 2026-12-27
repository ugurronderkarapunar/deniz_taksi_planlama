from datetime import date
from logic import shift_on, isbasi, kimin_yerine, havuz_durumu, cakisma_var, izinli

D = date
def test_joker_anchor_hafta_izni_then_five_gunduz_then_vc():
    a = D(2026, 12, 26)  # VÇ
    assert shift_on("JOKER 5", D(2026, 12, 27), None, D(2026, 12, 27)) == "HAFTA İZNİ"
    assert shift_on("JOKER 5", D(2026, 12, 27), None, D(2026, 12, 28)) == "GÜNDÜZ"
    assert shift_on("JOKER 5", D(2026, 12, 27), None, D(2027, 1, 1)) == "GÜNDÜZ"
    assert shift_on("JOKER 5", D(2026, 12, 27), None, D(2027, 1, 2)) == "VARDİYA ÇIKIŞI"

def test_joker_start_vc_on_26():
    s = dict
    assert shift_on("JOKER 5", D(2026, 12, 26), "VARDİYA ÇIKIŞI", D(2026, 12, 26)) == "VARDİYA ÇIKIŞI"
    assert shift_on("JOKER 5", D(2026, 12, 26), "VARDİYA ÇIKIŞI", D(2026, 12, 27)) == "HAFTA İZNİ"
    assert shift_on("JOKER 5", D(2026, 12, 26), "VARDİYA ÇIKIŞI", D(2026, 12, 28)) == "GÜNDÜZ"
    assert shift_on("JOKER 5", D(2026, 12, 26), "VARDİYA ÇIKIŞI", D(2027, 1, 2)) == "VARDİYA ÇIKIŞI"
    assert shift_on("JOKER 5", D(2026, 12, 26), "VARDİYA ÇIKIŞI", D(2027, 1, 3)) == "HAFTA İZNİ"

def test_rotasyon_return_from_leave_continues_cycle():
    # 26 = 1.GÜNDÜZ, 27 = 2.GÜNDÜZ, 28 = 1.GECE (izinden dönüş GECE)
    assert shift_on("ROTASYON 6", D(2026, 12, 26), "1.GÜNDÜZ", D(2026, 12, 28)) == "GECE"

def test_meydanci_ht_anchor():
    assert shift_on("MEYDANCI", D(2026, 12, 28), None, D(2026, 12, 28)) == "HAFTA TATİLİ"
    assert shift_on("MEYDANCI", D(2026, 12, 28), None, D(2026, 12, 29)) == "VARDİYA"
    assert shift_on("MEYDANCI", D(2026, 12, 28), None, D(2026, 12, 30)) == "VARDİYA ÇIKIŞI"

def test_before_anchor_none():
    assert shift_on("JOKER 5", D(2026, 12, 27), None, D(2026, 12, 26)) is None

def test_isbasi():
    assert isbasi(D(2026, 12, 27)) == D(2026, 12, 28)

LEAVES = [{"ad_soyad": "MEHTİ", "baslangic": D(2026, 12, 28), "bitis": D(2026, 12, 29), "yerine": None},
          {"ad_soyad": "ALİ", "baslangic": D(2026, 12, 28), "bitis": D(2026, 12, 28), "yerine": "X"}]
PEOPLE = {"MEHTİ": {"statu": "SABİT", "gemi": "HALİÇ 3"}, "ALİ": {"statu": "SABİT", "gemi": "HALİÇ 3"}}

def test_kimin_yerine_filters_by_ship_shift_and_assigned():
    shifts = {"MEHTİ": "GECE"}
    fn = lambda n, d: shifts.get(n)
    assert kimin_yerine(LEAVES, PEOPLE, "HALİÇ 3", "GECE", D(2026, 12, 28), fn) == ["MEHTİ"]
    assert kimin_yerine(LEAVES, PEOPLE, "HALİÇ 3", "GÜNDÜZ", D(2026, 12, 28), fn) == []
    assert kimin_yerine(LEAVES, PEOPLE, "BALAT", "GECE", D(2026, 12, 28), fn) == []

def test_havuz_states():
    asg = [{"kisi": "AHMET", "tarih": D(2026, 12, 28)}]
    st = havuz_durumu(asg, LEAVES, ["AHMET", "MEHTİ", "YUSUF"], D(2026, 12, 28), lambda n, d: "GÜNDÜZ")
    assert st == {"AHMET": "ATANDI", "MEHTİ": "İZİN", "YUSUF": "GÜNDÜZ"}

def test_cakisma():
    asg = [{"kisi": "AHMET", "tarih": D(2026, 12, 28)}]
    assert cakisma_var(asg, "AHMET", D(2026, 12, 28))
    assert not cakisma_var(asg, "AHMET", D(2026, 12, 29))

-- Personel Planlama: tablo kurulumu (Supabase SQL Editor'da bir kez çalıştırın)

create table if not exists people (
  id bigint generated always as identity primary key,
  sicil text,
  ad_soyad text not null unique,
  unvan text,
  telefon text,
  adres text,
  gemi text,
  statu text,
  created_at timestamptz default now()
);

create table if not exists leaves (
  id bigint generated always as identity primary key,
  ad_soyad text not null references people(ad_soyad) on update cascade,
  baslangic date not null,
  bitis date not null,
  izin_turu text,
  yerine text,
  created_at timestamptz default now(),
  check (bitis >= baslangic)
);

create table if not exists assignments (
  id bigint generated always as identity primary key,
  tarih date not null,
  vardiya text check (vardiya in ('GÜNDÜZ','GECE','MESAİ')),
  yer text not null,
  kisi text not null references people(ad_soyad) on update cascade,
  kimin_yerine text,
  not_metni text,
  created_at timestamptz default now()
);

create table if not exists eight_five (
  id bigint generated always as identity primary key,
  ad_soyad text not null references people(ad_soyad) on update cascade,
  yer text,
  not_metni text,
  created_at timestamptz default now()
);

-- Satır seviyesi güvenlik: yalnızca giriş yapmış kullanıcılar erişebilir
alter table people enable row level security;
alter table leaves enable row level security;
alter table assignments enable row level security;
alter table eight_five enable row level security;

create policy "auth_all_people" on people for all to authenticated using (true) with check (true);
create policy "auth_all_leaves" on leaves for all to authenticated using (true) with check (true);
create policy "auth_all_assignments" on assignments for all to authenticated using (true) with check (true);
create policy "auth_all_eight_five" on eight_five for all to authenticated using (true) with check (true);

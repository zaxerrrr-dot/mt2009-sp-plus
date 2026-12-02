<p align="center">
  <img src="Metin2-Launcher-GUI.Logo.png" alt="MT2009 Singleplayer PLUS" width="420">
</p>

<h1 align="center">MT2009 PLUS</h1>

<p align="center">
  <b>Botlarla dolu, yaşayan bir dünyası olan kendi tek oyunculu sunucun – bilgisayarında ya da VPS'te.</b>
</p>

<p align="center">
  <a href="README.md">Polski</a> · <a href="README_EN.md">English</a> · <b>Türkçe</b>
</p>

<p align="center">
  <a href="https://metin2sp.pl/"><img src="https://img.shields.io/badge/WWW-metin2sp.pl-C8102E?style=for-the-badge" alt="Web sitesi metin2sp.pl"></a>
  <a href="https://metin2sp.pl/wiki/en/"><img src="https://img.shields.io/badge/Wiki-rehberler_ve_sistemler-2E7D32?style=for-the-badge" alt="Wiki"></a>
  <a href="https://metin2sp.pl/discord"><img src="https://img.shields.io/badge/Discord-katıl-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord"></a>
  <a href="https://buycoffee.to/mt2009plus"><img src="https://img.shields.io/badge/Projeyi_destekle-bir_kahve_ısmarla-1E88E5?style=for-the-badge" alt="Projeyi destekle"></a>
</p>

---

## İçindekiler

- [MT2009 PLUS nedir](#mt2009-plus-nedir)
- [Öne çıkan özellikler](#öne-çıkan-özellikler)
- [Diller](#diller)
- [Gereksinimler](#gereksinimler)
- [Hızlı kurulum](#hızlı-kurulum)
- [Güncellemeler](#güncellemeler)
- [Paneller ve ItemShop](#paneller-ve-itemshop)
- [Yohara – geliştirilmekte olan alpha sürüm](#yohara--geliştirilmekte-olan-alpha-sürüm)
- [SSS](#sss)
- [Bağlantılar](#bağlantılar)
- [Destek](#destek)
- [Teşekkürler](#teşekkürler)
- [Lisans](#lisans)

---

## MT2009 PLUS nedir

MT2009 PLUS, kendi başına çalıştırdığın **tek oyunculu** bir sunucudur: kendi
bilgisayarında (Windows + Docker Desktop) ya da Linux'lu bir VPS'te açarsın,
dünyayı ise **botlar – sunucunun yönettiği gerçek karakterler** doldurur.
Botlar seviye atlar, grup kurar, zindanlara girer, ekipmanını geliştirir,
pazar açar, lonca kurar, savaşır ve sohbet eder. Tek başına oynarsın ama dünya
kalabalık bir sunucu gibi yaşar.

Projeyi botlu bir temel sürümden (upstream PlayerBots projesi, MIT lisansı)
başlatıp geliştirmeye devam ediyorum: yeni haritalar, zindanlar, sistemler,
eşyalar, web panelleri, launcher, istemci yamalayıcısı ve botlar için uzun bir
iyileştirme listesi. Her şey tek bir launcher ile kurulur ve kendi kendine
güncellenir.

> [!IMPORTANT]
> Bu depoda launcher, paneller, Linux portu, betikler ve benim değişikliklerim
> bulunur. **Oyun dosyaları burada yok.** İlk kurulum için **tam paket
> (sunucu + istemci)** gerekir; onu Discord'dan indirirsin:
> **[metin2sp.pl/discord](https://metin2sp.pl/discord)**. **Releases**
> sekmesinde yalnızca launcher'ın kendiliğinden indirdiği güncelleme paketleri
> (`metin2-*-update-*.zip`) vardır – ilk kurulum için kullanılamaz.

---

## Öne çıkan özellikler

### Gerçekten oynayan botlar

- **Tüm sınıflar, üç krallık** – botlar tek başına ve grup halinde savaşır,
  beceri, güçlendirme ve iksir kullanır, Metin taşı ve patron avlar.
- **Kendi gelişimleri** – aşama aşama kasılır, ekipman alıp yükseltir, efsun
  çevirir; kemer, tılsım, pet ve binek toplar.
- **Zindanlar, seferler ve baskınlar** – botlar zindanları grupça bitirir,
  patron seferleri ve baskınlar düzenler.
- **Ekonomi** – bot tezgâhları ve çevrimdışı pazarlar, arz ve satışa göre
  değişen fiyatlar, bot–bot ve bot–oyuncu ticareti, Müzayede Evi.
- **Sosyal hayat** – loncalar ve lonca savaşları, düellolar, sohbet ve botlarla
  konuşma, kişilikler, sunucu "efsaneleri", unvanlı haftalık sıralamalar.
- **Yoldaş** – seni takip eden, gruba liderlik eden, balık tutan ve alışveriş
  yapan kendi botun.
- Aynı anda **2500 bota** kadar; sayıyı launcher'daki kaydırıcıdan ya da
  panelden ayarlarsın.

Devamı: [Botlar nasıl çalışır](https://metin2sp.pl/wiki/en/bots/) ·
[Botlarla oynamak](https://metin2sp.pl/wiki/en/playing-with-bots/)

### Dünya, haritalar ve zindanlar

- **Arezzo modülü** – yeni haritalar ve zindanlar, 90. seviye haritaları,
  Yılan Vadisi ve Devler Diyarı, Büyülü Orman, Atlantis Harabeleri.
- **Zindanlar**: Zodyak Tapınağı, Ochao Tapınağı, Razador ve Nemere, Mavi
  Ejderha, Şeytan Katakombu, Sürgün Mağarası V2 ve daha fazlası.
- **CH1–CH4 kanalları**, ışınlanma haritası, patronların üstünde kurukafa
  işareti, oyun içi drop wikisi.

Devamı: [Zindanlar](https://metin2sp.pl/wiki/en/dungeons/) ·
[Arezzo](https://metin2sp.pl/wiki/en/arezzo/)

### Sistemler ve eşyalar

- **3200'den fazla yeni eşya**: kostümler, saç modelleri, silah kaplamaları,
  kuşaklar, binekler ve petler (ganimeti senin yerine toplayanlar dahil).
- **Ejderha Taşı Simyası**, **Seon-Hae (6. ve 7. efsun)**, kemerler, elementler
  ve tılsımlar, mücevherli takılar, **Canavar Kartları**, Uyanış Ritüeli,
  30. seviyeye kadar at.
- **Battle Pass**, etkinlik takvimi ve yöneticisi, **mini oyunlar** (Okey
  kartları, Yut Nori, Kralı Yakala ve diğerleri), Çarkıfelek, Cadılar Bayramı,
  hazine avı.
- **Efsun değiştirici**, kostüm efsunları ve setleri, kostüm gizleme, eşya
  istifleme, çöp kutusu, koleksiyoncu deposu.

Devamı: [Simya](https://metin2sp.pl/wiki/en/dragon-stone-alchemy/) ·
[Seon-Hae](https://metin2sp.pl/wiki/en/seon-hae/) ·
[Kostümler](https://metin2sp.pl/wiki/en/costumes/) ·
[Petler](https://metin2sp.pl/wiki/en/pets/) ·
[Battle Pass](https://metin2sp.pl/wiki/en/battle-pass/) ·
[Mini oyunlar](https://metin2sp.pl/wiki/en/minigames/) ·
[Canavar Kartları](https://metin2sp.pl/wiki/en/monster-cards/)

### Ticaret ve konfor

- **Çevrimdışı pazarlar**, **Müzayede Evi**, mağaza ve pazar arama.
- Toplama filtresi, iksir ve beceri desteğiyle **Otomatik Av** (**K** tuşu).
- Oyun içinde ve tarayıcıda **ItemShop**, bonus kodları, panelden verilen
  Ejderha Paraları.
- Özel kısayol tuşları, etkinlik penceresi, canavar drop önizlemesi.

Devamı: [Otomatik Av](https://metin2sp.pl/wiki/en/auto-hunt/) ·
[Çevrimdışı pazarlar](https://metin2sp.pl/wiki/en/offline-shops/) ·
[Müzayede Evi](https://metin2sp.pl/wiki/en/auction-house/) ·
[ItemShop](https://metin2sp.pl/wiki/en/itemshop/)

### Tamamen senin kontrolünde bir sunucu

- **Windows launcher** – kurulum, başlatma, güncellemeler, bot sayısı, dünya
  yedeği, veritabanı erişimi ve sunucuyu VPS'e gönderme; hepsi düğmelerle.
- **İki web paneli** – oranlar, etkinlikler, botlar, oyuncular, ItemShop,
  kayıtlar ve dosyalarla uğraşmadan çalışan **Veritabanı Düzenleyicisi**
  (eşyalar, canavarlar, drop, görevler, üretim).
- **MT2009-Patcher** – istemciyi günceller ve kendi sunucunun Veritabanı
  Düzenleyicisi'nde değiştirdiğin eşya verilerini kendisi indirir.
- **COOP** – arkadaşlarını dünyana davet et; onlara yalnızca istemci yeter.
- Tek düğmeyle **dünya yedeği**; güncellemeler veritabanına asla dokunmaz.

Devamı: [Launcher](https://metin2sp.pl/wiki/en/launcher/) ·
[Web panelleri](https://metin2sp.pl/wiki/en/web-panels/) ·
[Veritabanı](https://metin2sp.pl/wiki/en/database/) ·
[COOP](https://metin2sp.pl/wiki/en/coop/) ·
[Dünya yedeği](https://metin2sp.pl/wiki/en/world-backup/)

Tüm değişiklik geçmişi: [CHANGELOG.md](CHANGELOG.md) (Lehçe) ·
[Wiki'de 2.x güncellemeleri](https://metin2sp.pl/wiki/en/updates-2x/)

---

## Diller

**2.44.0** sürümünden itibaren oyun **13 dilde** çalışır – Lehçe ve 12 çeviri:

| | | | |
|---|---|---|---|
| Polski (PL) | English (EN) | Deutsch (DE) | **Türkçe (TR)** |
| Română (RO) | Español (ES) | Italiano (IT) | Français (FR) |
| Português (PT) | Čeština (CZ) | Magyar (HU) | Ελληνικά (GR) |
| العربية (AR) | | | |

- **Her oyuncu kendi dilini seçer** – istemcide giriş ekranındaki
  **"Language"** düğmesinden, Ayarlar'dan (Dil) ya da Oyun Seçenekleri'nden
  (Esc). Yeni dil istemci yeniden başlatılınca geçerli olur; sunucu seçimi
  karakterinle birlikte hatırlar.
- **`/lang` komutu** – `/lang en`, `/lang de`, `/lang tr`… karakterin için
  sunucu metinlerinin dilini değiştirir; tek başına `/lang` geçerli dili ve
  listeyi gösterir, `/lang default` sunucunun diline döner.
- **2.44.0** sunucu ve **2.0.72** istemci gerekir (MT2009-Patcher kendisi
  indirir).
- Çevrilenler: istemci pencereleri, sunucu mesajları, **görevler ve NPC
  konuşmaları**, eşya ve canavar adları, **botların söyledikleri**, **web
  panelleri** ve **ItemShop**.
- Sunucunun varsayılan dili launcher'dan, panelden ya da `.env` dosyasından
  ayarlanır (`M2_DEFAULT_LANGUAGE`, varsayılan `pl`).
- Oyuncu sohbeti, fısıltılar, lonca ve grup sohbeti çevrilmez.

Devamı: [Oyun dilleri](https://metin2sp.pl/wiki/en/game-languages/)

---

## Gereksinimler

| | Windows (kendi bilgisayarında) | Linux / VPS |
|---|---|---|
| Sistem | Windows 10 ya da 11, 64 bit | Debian ya da Ubuntu, x86_64 |
| İşlemci | Sanallaştırması açık Intel / AMD (VT-x / SVM) | Intel / AMD (ARM desteklenmez) |
| RAM | 8 GB (daha az botla 4 GB) | 8 GB (takas dosyasıyla 4 GB) |
| Disk | 60–80 GB boş alan | 60–80 GB |
| Yazılım | [Docker Desktop](https://www.docker.com/products/docker-desktop/) | Docker (kurulum betiği kendisi kurar) |

Devamı: [Sistem gereksinimleri](https://metin2sp.pl/wiki/en/system-requirements/)

---

## Hızlı kurulum

Adım adım anlatım mı istiyorsun?
**[Kurulum rehberine](https://metin2sp.pl/wiki/en/setup-guide/)** göz at.

### Windows – launcher

1. **[Docker Desktop](https://www.docker.com/products/docker-desktop/)**'ı kur
   ve çalıştır. Yeşil *Engine running* yazısını bekle.
2. **MT2009 PLUS tam paketini** Discord'dan indir
   ([metin2sp.pl/discord](https://metin2sp.pl/discord)) ve yeni, boş bir klasöre
   çıkar; örneğin `C:\MT2009Plus\` (boşluksuz ve özel karaktersiz bir yol en
   güvenlisidir).
3. Sunucu klasöründeki **`Metin2-Launcher-GUI.bat`** dosyasını çalıştır.
4. Önce **1. ZAINSTALUJ / PRZYGOTUJ** (kur / hazırla), sonra **2. GRAJ** (oyna)
   düğmesine tıkla. İlk açılış on dakikadan bir saate kadar sürebilir: Docker
   sunucuyu derler ve botlu veritabanını oluşturur.
5. Kayıt sayfasından (`http://127.0.0.1:7788/register`) hesap aç ve oyuna gir.

Sunucu yalnızca `127.0.0.1` üzerinde dinler – internete hiçbir şey açılmaz.
Veritabanı ve panel şifreleri ilk açılışta rastgele üretilir ve yalnızca senin
bilgisayarında, `linux-port\docker\.env` dosyasında tutulur.

Devamı: [Kurulum (Windows)](https://metin2sp.pl/wiki/en/installation-windows/) ·
[Sorun giderme](https://metin2sp.pl/wiki/en/troubleshooting/)

### Linux / VPS

Yeni bir VPS'te (root olarak) iki komut yeter – kurulum betiği tam sunucu
paketini indirir, en son sürüme günceller, Docker'ı kurar ve sunucuyu derler:

```sh
wget -O instaluj-vps.sh https://metin2sp.pl/wiki/pobierz/instaluj-vps.sh
sh instaluj-vps.sh
```

Diğer yollar:

- **Windows launcher'ından** – **SERWER NA VPS** düğmesi sunucu klasörünü SSH
  ile gönderir ve VPS'e kurar.
- **Elle** – sunucu klasörünü VPS'e yükle ve
  `sudo sh linux-port/tools/vps-install.sh` komutunu çalıştır (`status`,
  `update`, `passwords` ve `logs` aynı betiğin diğer komutlarıdır).

VPS'te panellere yalnızca yerelden erişilir – SSH tüneliyle açarsın.

Devamı: [Linux / VPS kurulumu](https://metin2sp.pl/wiki/en/linux-vps/)

---

## Güncellemeler

Güncellemeler **bu depodan** gelir. Başka projelerin kurulum ya da güncelleme
araçlarını kullanma – değişikliklerin üzerine yazarlar.

| Ne | Windows | Linux / VPS |
|---|---|---|
| Sunucu | launcher açılışta kendisi kontrol eder; **SPRAWDŹ AKTUALIZACJE** düğmesi | `sudo sh linux-port/tools/update.sh run` ya da `vps-install.sh update` |
| İstemci | **MT2009-Patcher** (**AKTUALIZUJ KLIENTA** düğmesi) | — |
| Değişiklik listesi | [CHANGELOG.md](CHANGELOG.md), paneller, [wiki](https://metin2sp.pl/wiki/en/updates-2x/) | `update.sh check` sürümleri gösterir |

- Güncelleme **veritabanına dokunmaz** – hesaplar, karakterler ve botlar
  yerinde kalır. `.env` de değişmez. Launcher, değiştirdiği her dosyanın
  yedeğini `backups` klasörüne alır.
- Her paket SHA-256 ile doğrulanır; GitHub'a ulaşılamazsa launcher ve patcher
  yedek güncelleme sunucusunu kullanır.
- Sunucu ve istemcinin sürüm numaraları ayrıdır ([VERSION](VERSION) ve
  [CLIENT_VERSION](CLIENT_VERSION)).

Devamı: [Güncellemeler](https://metin2sp.pl/wiki/en/updates/)

---

## Paneller ve ItemShop

Sunucu açıldıktan sonra tarayıcıda şunlar çalışır:

| Adres | Ne işe yarar |
|---|---|
| `http://127.0.0.1:7790` | **Gelişmiş panel (Seban)** – canlı harita, profiller ve sıralamalar, ekonomi, botlar, etkinlikler, Battle Pass, ItemShop, **Veritabanı Düzenleyicisi**, sunucu ayarları (`.env`), kayıtlar |
| `http://127.0.0.1:7788` | **Klasik panel** – oranlar, oyuncular, bot haritası (`/map`), hesap kaydı (`/register`), güncellemeler |
| `http://127.0.0.1:7791` | Tarayıcıda **ItemShop** – oyunda açılanın aynısı |

- Panellere yalnızca kendi bilgisayarından erişilir; şifreyi launcher gösterir
  (**OTWÓRZ PANEL WWW**).
- 2.44.0'dan itibaren panellerde ve ItemShop'ta dil seçimi var (13 dil).
- MariaDB yerelde erişilebilir (`127.0.0.1:3306`); **DANE DO BAZY (NAVICAT)**
  düğmesi sunucu adresini, portu ve şifreleri gösterir.

Devamı: [Web panelleri](https://metin2sp.pl/wiki/en/web-panels/) ·
[ItemShop](https://metin2sp.pl/wiki/en/itemshop/) ·
[Veritabanı](https://metin2sp.pl/wiki/en/database/) ·
[GM komutları](https://metin2sp.pl/wiki/en/gm/)

---

## Yohara – geliştirilmekte olan alpha sürüm

<p align="center">
  <img src="Metin2-Launcher-GUI.Background.png" alt="MT2009 PLUS Yohara" width="100%">
</p>

**Yohara**, MT2009 PLUS'ın 2.x ile birlikte geliştirdiğim **3.x** serisidir:
yeni bir kıta, Şampiyon Seviyesi, bir düzineden fazla yeni zindan, +15'e kadar
ekipman ve onlarca yeni sistem – üstelik botlar da bunların hepsini seninle
birlikte kullanır.

> [!WARNING]
> Yohara **alpha** aşamasındadır (sürümler `-test` ekiyle çıkar). Sık
> güncellenir, hızlı değişir ve hata içerebilir. **Ayrı bir sürümdür**: kendi
> sunucu paketi, kendi istemcisi ve kendi yamalayıcısı vardır
> (`MT2009-Yohara-Patcher.exe`). Bu depo (`main` dalı) kararlı 2.x serisidir.

### Yohara neler ekliyor

**Dünya ve karakter gelişimi**

- **Yeni kıta**: Ejderha Ateşi Burnu, Yeni Kıta Limanı ve 120. seviyeden
  itibaren dokuz Yohara haritası; ayrıca 90. seviyeden üç harita daha.
- 120. seviyeden sonra **Şampiyon Seviyesi** (30'a kadar), **Sung Ma İradesi**
  ve **İsabet** – Yohara haritalarının istediği yeni özellikler.
- **Elementler Krallığı** (9 element bölgesi) ve Doğa Güçleri Platosu.
- 2 saatte bir **Dünya Patronu**; hasar sıralaması ve sezonlarla.
- Her yol için 9. beceri, karşılıklar ve güçlendiriciler, beceri renkleri.

**Zindanlar**

- **Gemi Savunması (Hydra)**, Meley'in Sığınağı, Balathor'un Mahzeni (loncalar
  için), Gnoll Mağaraları, Yılan Tapınağı, Kuzey Rüzgârı Derinlikleri
  (Alastor), Enigma Tapınağı.
- **Sung Mahi Kulesi** – tek başına 50 kat, sezonlar ve sıralamayla.
- **Uyanmış zindanlar** ve **Zaman Yarıkları**, Kolezyum Arenası (1v1, 3v3 ve
  5v5 PvP).

**Ekipman ve sistemler**

- **+0…+15** Yılan ve Kara Ejderha ekipmanı, ekipman setleri, yeşim takılar,
  Sung Ma Eldivenleri, İrade Tılsımları, Aura Kıyafeti, dönüştürme.
- Tam efsun havuzuyla **Seon-Hae (6. ve 7. efsun)**, silaha element büyüsü,
  **Dövme Rünleri**, Gaya taşları, Enerji Sistemi.
- 4 ekipman sayfalı Envanter v2, Ek Envanter, oyun içi ansiklopedi, NPC
  bulucu, yeni üretim penceresi.
- Yeni evcil hayvan sistemi (evrimler, beceriler), 40. seviyeye kadar at,
  Buffi.
- 40. seviyeye kadar loncalar, Dongan'da lonca arazileri, lonca türbeleri.

**Yol arkadaşları, mağaza ve etkinlikler**

- **Paralı Askerler** – kendin oluşturup donattığın ve savaşa, hatta zindanlara
  götürdüğün kendi ekibin.
- **ItemShop V3** – hızlı satın alma, **Tombola** (günlük çekiliş), Hızlı
  Müzayede, günün teklifleri.
- **YOHARA+** – rütbeleri, günlük güçlendirmeleri ve kendi görevleri olan
  hesap üyeliği.
- Yeni **Battle Pass**, Kan Ritüeli ve Ruh Ruleti, Kader Çarkı, yeni
  etkinlikler.

**Botlar ve sunucu**

- Botlar Hydra'ya gider, Şampiyon olur, her haritanın elementine göre direnç
  kasar, Yohara zindanlarını yapar, ItemShop V3'ten alışveriş eder ve Tombola
  oynar.
- **Çok dillilik** – istemcide, sunucuda, panellerde ve ItemShop'ta 13 dil
  (2.44.0'daki çeviriler buradan geldi).
- Yeni MT2009 Yohara paneli (9 gruplu menü, arama, oyuncu sayfası), sunucular
  arası karakter aktarımı sunan destekçi merkezi (hub), otomatik güncellemeler
  ve – deneysel bir seçenek olarak – tarayıcıda oyun.

### Yohara nasıl oynanır

- **Kendi sunucunda** – Yohara, projeyi destekleyenlere açıktır (tutar fark
  etmez). Destekten sonra Discord'da Destekçi rolünü ve bir **destekçi kodu**
  alırsın. 2.43.0 ya da daha yeni bir sunucu, launcher'daki tek bir düğmeyle
  (**AKTUALIZUJ DO YOHARY**) Yohara'ya geçer (VPS'te:
  `sudo sh linux-port/tools/vps-install.sh yohara KODUN`). Launcher önce
  veritabanının yedeğini alır; karakterler, eşyalar, loncalar ve botlar kalır.
- **Hiçbir şey kurmadan** – YOHARA topluluk sunucusu herkese açık:
  **[sv.metin2sp.pl](https://sv.metin2sp.pl/)**.

Devamı (İngilizce wiki): [Yohara rehberi](https://metin2sp.pl/wiki/en/yohara/) ·
[Yohara haberleri](https://metin2sp.pl/wiki/en/news/) ·
[Yohara haritaları](https://metin2sp.pl/wiki/en/yohara-maps/) ·
[Şampiyon Seviyesi](https://metin2sp.pl/wiki/en/champion-level/) ·
[Gemi Savunması](https://metin2sp.pl/wiki/en/ship-defence/) ·
[Elementler Krallığı](https://metin2sp.pl/wiki/en/kingdom-of-the-elements/) ·
[Paralı Askerler](https://metin2sp.pl/wiki/en/mercenaries/) ·
[Tombola](https://metin2sp.pl/wiki/en/tombola/) ·
[YOHARA+](https://metin2sp.pl/wiki/en/yohara-plus/) ·
[Dövme Rünleri](https://metin2sp.pl/wiki/en/forging-runes/) ·
[Yeni kıtada botlar](https://metin2sp.pl/wiki/en/bots-new-continent/)

---

## SSS

**Bu çevrimiçi bir oyun mu?**
Hayır. Sunucu senin makinende çalışır ve varsayılan olarak yalnızca
`127.0.0.1` üzerinde dinler. Diğer oyuncuların yerini botlar alır.
Arkadaşlarınla oynamak için [COOP](https://metin2sp.pl/wiki/en/coop/) kullan ya
da sunucuyu bir VPS'e kur.

**Oyunu nereden indiririm?**
Tam paket (sunucu + istemci) Discord'da:
[metin2sp.pl/discord](https://metin2sp.pl/discord). Releases sekmesindeki
paketler yalnızca güncellemedir.

**Nasıl hesap açarım?**
Sunucu çalışırken `http://127.0.0.1:7788/register` adresini aç; kullanıcı adı,
şifre ve 7 haneli karakter silme kodu gir.

**Bot sayısını nasıl değiştiririm?**
Launcher'da **LICZBA BOTÓW** düğmesiyle; VPS'te panelden ya da `.env`
dosyasından (`PLAYERBOT_AUTOSPAWN_COUNT`). Daha çok bot, daha çok RAM ve
işlemci ister.

**Oyunun dilini nasıl değiştiririm?**
İstemcide: giriş ekranındaki "Language" düğmesinden ya da Oyun
Seçenekleri'nden; oyun içinde `/lang` komutuyla da olur. 2.44.0 sunucu ve
2.0.72 istemci gerekir – bkz. [Diller](#diller).

**Güncelleme karakterlerimi siler mi?**
Hayır. Güncellemeler veritabanına ve `.env` dosyasına dokunmaz. Büyük bir
değişiklikten önce ayrıca
[dünya yedeği](https://metin2sp.pl/wiki/en/world-backup/) alabilirsin.

**Docker sanallaştırmanın algılanmadığını söylüyor. Ne yapmalıyım?**
BIOS/UEFI'de sanallaştırmayı ve gerekli Windows özelliklerini aç – adım adım:
[Sorun giderme](https://metin2sp.pl/wiki/en/troubleshooting/).

**Dünyamı kaybetmeden 2.x'ten Yohara'ya geçebilir miyim?**
Evet – **AKTUALIZUJ DO YOHARY** karakterleri, eşyaları, loncaları ve botları
korur, öncesinde de veritabanının yedeğini alır. Bkz.
[Yohara bölümü](#yohara--geliştirilmekte-olan-alpha-sürüm).

**Hatayı nereye bildiririm?**
[Discord](https://metin2sp.pl/discord)'da, hata kanalına – mümkünse
launcher'ın oluşturduğu kayıt paketiyle birlikte.

Daha fazla soru ve cevap: [Wiki'de SSS](https://metin2sp.pl/wiki/en/faq/)

---

## Bağlantılar

| | |
|---|---|
| Proje sitesi | **[metin2sp.pl](https://metin2sp.pl/)** |
| Wiki | **[metin2sp.pl/wiki/en](https://metin2sp.pl/wiki/en/)** (İngilizce) · [Polski](https://metin2sp.pl/wiki/) |
| Discord | **[metin2sp.pl/discord](https://metin2sp.pl/discord)** |
| Değişiklik listesi | [CHANGELOG.md](CHANGELOG.md) · [Yenilikler](https://metin2sp.pl/wiki/en/whats-new/) |
| YOHARA topluluk sunucusu | [sv.metin2sp.pl](https://sv.metin2sp.pl/) |

**En çok lazım olan wiki sayfaları** (İngilizce)

- Başlangıç: [Kurulum rehberi](https://metin2sp.pl/wiki/en/setup-guide/) ·
  [Kurulum (Windows)](https://metin2sp.pl/wiki/en/installation-windows/) ·
  [Linux / VPS](https://metin2sp.pl/wiki/en/linux-vps/) ·
  [Gereksinimler](https://metin2sp.pl/wiki/en/system-requirements/) ·
  [Launcher](https://metin2sp.pl/wiki/en/launcher/)
- Sunucu: [Güncellemeler](https://metin2sp.pl/wiki/en/updates/) ·
  [Web panelleri](https://metin2sp.pl/wiki/en/web-panels/) ·
  [Veritabanı](https://metin2sp.pl/wiki/en/database/) ·
  [Dünya yedeği](https://metin2sp.pl/wiki/en/world-backup/) ·
  [GM komutları](https://metin2sp.pl/wiki/en/gm/)
- Oyun: [Botlar](https://metin2sp.pl/wiki/en/bots/) ·
  [Zindanlar](https://metin2sp.pl/wiki/en/dungeons/) ·
  [ItemShop](https://metin2sp.pl/wiki/en/itemshop/) ·
  [Etkinlikler](https://metin2sp.pl/wiki/en/events/) ·
  [Oyun dilleri](https://metin2sp.pl/wiki/en/game-languages/) ·
  [SSS](https://metin2sp.pl/wiki/en/faq/) ·
  [Sorun giderme](https://metin2sp.pl/wiki/en/troubleshooting/)

**Depodaki belgeler**

- [docs/INSTALL_EN.md](docs/INSTALL_EN.md) – elle kurulum (İngilizce).
- [docs/DEVELOPMENT_EN.md](docs/DEVELOPMENT_EN.md) – derleme ve hata ayıklama
  (İngilizce).
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) – botların mimarisi.
- [UNINSTALL.md](UNINSTALL.md) – sunucuyu kaldırma.
- [CONTRIBUTING.md](CONTRIBUTING.md) – katkıda bulunma.

---

## Destek

MT2009 PLUS'ı boş zamanlarımda geliştiriyor ve ücretsiz paylaşıyorum. Proje
hoşuna gittiyse ve gelişmesine katkıda bulunmak istersen bana bir kahve
ısmarlayabilirsin:

**[buycoffee.to/mt2009plus](https://buycoffee.to/mt2009plus)**

Destekçiler Discord'da Destekçi rolünü ve Yohara'yı kendi sunucularında açan
kodu alır. [Discord](https://metin2sp.pl/discord)'da hata bildirmek ve fikir
paylaşmak da en az bu kadar değerli.

---

## Teşekkürler

MT2009 PLUS'ın çekirdeği upstream PlayerBots projesidir (MIT lisansı). Sonraki
tüm değişiklikleri **ZAXEP/SIZOWSKI** ekliyor.

Katkıda bulunanlara özel teşekkürler:

- **Digi Rasta** – Uyanış Ritüeli ve uyanmış silahlar, +9'a kadar ruh taşları,
  30. seviyeye kadar at, Canavar Kartları ve düzeltme paketleri.
- **Vekirion** – drop wikisi, kısayol tuşları, simya geliştirme, tekrarlanabilir
  Battle Pass görevleri.
- **blaki** – geliştirilmiş Otomatik Av sistemi.
- **BestStudio** – Yohara'da kullanılan Battle Pass sistemi (yazarın izniyle).

---

## Lisans

MT2009 PLUS, **CC BY-NC-SA 4.0** (Atıf – Gayriticari – Aynı Lisansla Paylaş)
lisanslı açık kaynak bir projedir; bkz. [LICENSE](LICENSE). Yazarları
belirttiğin, ondan para kazanmadığın ve kendi sürümünü aynı lisansla
paylaştığın sürece paketi kopyalayabilir, paylaşabilir ve değiştirebilirsin.
Eski bölümler MIT lisanslıdır: [LICENSE-MIT.txt](LICENSE-MIT.txt).

Oyun sunucusunun kodu, oyun verileri ve istemci ne temel projenin yazarlarına
ne de bana aittir – herhangi bir şeyi paylaşmadan önce
[NOTICE.md](NOTICE.md) dosyasını oku.

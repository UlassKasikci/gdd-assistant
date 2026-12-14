# Tozlu Kasaba (Unity 6 prototip, v0.5)

My Mini Mart tarzı **arcade idle** oyun, tamamen Vahşi Batı kasabası mantığıyla: saloon, maden, demirci, banka, haydutlar. Telefon (dikey) ve tablet (yatay) için ayarlı.
Tüm modeller, arayüz ve sesler koddan üretilir; `World` boş sahnede kendini kurar.

## Grafik (v0.3)
- **URP** (Unity'nin içinde gelen 17.4, internet gerekmez): yumuşak gölgeler, SSAO (ortam gölgesi), 4x MSAA, HDR, linear renk.
  `Setup Project` pipeline'ı (`Assets/Settings`) ve malzeme şablonlarını (`Assets/Resources/Materials`) kurar.
- Post-processing koddan (`FX.PostProcessing`): neutral tonemapping, renk düzenleme, bloom (ateş, fener, saloon camları parlar), vinyet.
- Yuvarlatılmış köşeli meshler (`MeshGen.RoundedBox`) ve prosedürel dokular (`Textures`: ahşap damarı, döşeme tahtası, kum, taş, metal).
- Chibi karakterler: büyük kafa, parlak gözler, allık, kıvrık kenarlı şapka.
- Efektler (`FX`): yürürken toz, baca ve kamp ateşi dumanı, örste kıvılcım, para parıltısı, açılışta konfeti.
- Çevre: uzakta kızıl mesa kayalıkları, adaçayı çalıları, çakıllar, inek kafatası, terasta ışık zinciri.
- Mobilde performans henüz ölçülmedi; gerekirse SSAO/MSAA düşük cihazlarda kapatılabilir.

## Oynanış döngüsü
1. Joystick ile (ekranın herhangi bir yerine bas, sürükle) **Sarsaparilla fıçılarına** yürü: dolu bardaklar kucağına yığılır.
2. Tezgâhın arkasındaki alana gir: mallar tezgâha dizilir. Kovboylar alır, kasada sıraya girer.
3. Kasanın arkasında durunca hizmet edersin; yanında biriken dolarların üstünden geç.
4. Parayı **"$" pedlerine** harca (üstünde durunca para akar): kasaba büyür.
5. Kullanamadığın malı ön soldaki **ÇÖP** variline at.

### Western ekonomi
| Zincir | Nasıl |
|---|---|
| Sarsaparilla | Fıçılar → Sarsaparilla tezgâhı ($4) |
| Fasulye | Chuckwagon'daki kazan → Fasulye tezgâhı ($7) |
| Nal | Madenden demir cevheri → **Demirci örsüne** bırak (nal döver) → nalları al → Nal tezgâhı ($14) |
| Altın | Dereden altın topla → **Bankaya** götür → bankanın yanındaki nakit ($12/altın) |

**Haydutlar** (nal ticareti açılınca): maskeli haydut yoldan gelip kasanın yanındaki paraları çuvalına doldurur.
Üstüne yürü: çalınan para geri gelir, **$25 ödül** alırsın. Kaçarsa çaldıkları gider.
**Posta arabası**: açılınca her 40 sn'de bir gelip kapıda 4 müşteri indirir.
**Saloon Terası**: sarsaparilla alanların bir kısmı masaya oturup içer; giderken kirli bardak + $3 bahşiş bırakır.
Masa temizlenmeden kimse oturamaz: bardakları topla, **bulaşık leğenine** götür.
**Ahır**: atlı yolcular boş bölmeye girer; saman yığınından 2 balya taşıyınca at yer, atlı $24 öder.
**Şerif Ofisi**: yardımcı şerif haydutları kendisi kovalar.
**Tren İstasyonu** (yolun güneyi): yük treni 2–3 mallık sipariş getirir (sarsaparilla, fasulye, nal, altın, saman).
Malları perondaki **YÜKLE** alanına getir; 150 sn içinde dolarsa büyük ödeme peronun yanındaki yığına gelir.
Tren gelince sağ üstte "TREN BEKLİYOR" kartı süreyi gösterir.

### Seviye ve görevler (v0.4)
- **Kasaba seviyesi**: her satış +1 XP, haydut +10, at besleme +4, nal/altın/bardak +1, tren +30, açılış +20, görev ödülü XP'si.
  Seviye atlayınca $25×seviye ödül. Sonraki seviye için 80 + 70×(seviye−1) XP.
- Bazı açılışlar seviye ister (pedde "Seviye N" yazar): Teras 3, Ahır 4, Şerif 5, Geniş Tezgâhlar 6, Tren 7, Telgraf/Vagon 8, Ün 10.
- **Görevler**: sol üstte hep 3 görev (sat, hizmet et, haydut yakala, at besle, bardak yıka, nal döv, altın götür, tren doldur);
  sadece açık olan işlerden seçilir, seviyeyle büyür. Bitince karta dokun: para + XP.

| Açılış | Fiyat | Şart |
|---|---|---|
| Fasulye Kazanı | $25 | – |
| Fasulye Tezgâhı | $35 | Kazan |
| Gümüş Mahmuz (+%20 hız) | $50 | Fasulye Tezgâhı |
| Demir Madeni | $90 | Fasulye Tezgâhı |
| Demirci Örsü | $110 | Maden |
| Nal Tezgâhı | $130 | Demirci |
| Deri Heybe (+4 taşıma) | $100 | Mahmuz |
| Barmen (kasaya bakar) | $180 | Nal Tezgâhı |
| Altın Deresi | $200 | Nal Tezgâhı |
| Banka | $160 | Altın Deresi |
| Kovboy Çırak (sarsaparilla + fasulye taşır) | $280 | Barmen |
| Posta Arabası | $300 | Banka |
| Sadık At (+%30 hız, +3 taşıma) | $450 | Çırak + Posta Arabası |
| Usta Fıçıcı (sarsaparilla %40 hızlı) | $240 | Barmen |
| Dinamit (maden %40, dere %25 hızlı) | $320 | Banka |
| Saloon Terası (3 masa, bulaşık leğeni) | $260 | Çırak, Sv.3 |
| Çelik Örs (demirci 2 kat hızlı) | $340 | Dinamit |
| Ahır (3 bölme, saman yığını) | $400 | Posta Arabası, Sv.4 |
| Seyis (samanı otomatik taşır) | $480 | Ahır |
| Şerif Ofisi (haydut kovalayan yardımcı) | $600 | Sadık At, Sv.5 |
| Geniş Tezgâhlar (tezgâha 12 mal) | $900 | Teras, Sv.6 |
| Tren İstasyonu | $1200 | Ahır, Sv.7 |
| Telgraf Hattı (tren 75→45 sn) | $1500 | İstasyon, Sv.8 |
| Yük Vagonu (tren ödülü +%50, 3 vagon) | $1800 | İstasyon, Sv.8 |
| Kasaba Ünü (fiyatlar +%25) | $2500 | Vagon + Şerif, Sv.10 |

Tüm denge `Assets/Scripts/Core/Economy.cs` içinde (`Rules`). Eski çiftlik prototipinin kaydı açılırken sadece para korunur.

## Geç oyun: Geliştir, Dükkân, Efsane (v0.5)
Sağ altta **GELİŞTİR** ve **DÜKKÂN**, sol altta **EFSANE** düğmeleri (telefonda tek, tablette iki sütunlu panel).
- **Geliştir**: her istasyona 5 seviye. Fıçılar, kazan, maden, dere, saman yığını, demirci: seviye başı +%10 üretim hızı;
  Tezgâhlar +%8 fiyat; Kasa +%20 hizmet hızı; Heybe +1 taşıma. Fiyat taban × 1.9^seviye ($150–$400'den başlar).
- **Kovboy Dükkânı**: şapka (kara, beyaz, kızıl, altın), yelek (mavi, kırmızı, yeşil, gümüş), at rengi (kara, ak, altın yeleli)
  ve kasaba süsleri (kaktüs saksıları, bayrak direği, taş kuyu, yol fenerleri, altın kovboy heykeli). $600–$8.000.
- **Efsane (prestij)**: 25/25 açılış ve seviye 10 olunca açılır. Açılışlar, seviye, para, görevler ve geliştirmeler sıfırlanır;
  1 + √(bu turda kazanılan / 4000) **Şerif Yıldızı** kazanırsın. Her yıldız tüm fiyatlara +%10 ve başlangıçta $100 verir.
  Kozmetikler, süsler ve yıldızlar kalır. (~$19.000'lik bir tur = 3 yıldız.)
- Görevlere **Para topla** eklendi (başta 3 farklı görev olsun diye).

## Çalıştırma
- Unity Hub → **Add → Add project from disk** → bu klasör (Unity 6000.4.6f1). `Tools > Tozlu Kasaba > Setup Project` → `Assets/Scenes/Main` → Play.
- Klavye: WASD / ok tuşları; fare: tıkla-sürükle.
- Mac test: `Tools > Tozlu Kasaba > Build Mac App` → `~/Desktop/TozluKasaba.app`.

## Mobil
- `Setup Project` dikey + yatay otomatik döndürme, iPhone + iPad, Android API 26+, safe area ayarlarını yapar.
  Dikeyde kamera dar ve uzak (telefon), yatayda geniş (tablet); HUD yönlendirmeye göre ölçeklenir.
- **Android/iOS build için modül gerekli:** Unity Hub → Installs → 6000.4.6f1 → ⚙ → Add modules →
  *Android Build Support* (OpenJDK + SDK/NDK dahil) ve/veya *iOS Build Support*. Sonra:
  - `Tools > Tozlu Kasaba > Build Android APK` → `~/Desktop/TozluKasaba.apk` (telefona kopyalayıp kur)
  - `Tools > Tozlu Kasaba > Build iOS (Xcode project)` → `~/Desktop/TozluKasaba_iOS` → Xcode ile cihaza.

## Test
- Mantık testleri: `Tools > Tozlu Kasaba > Run Logic Tests` (batch: `-executeMethod TozluKasaba.EditorTools.KasabaLogicTests.RunBatch`).
- Uçtan uca: bot oyunu oynar, ekran görüntüsü + rapor yazar, kayda dokunmaz:
  `TozluKasaba.app/Contents/MacOS/Tozlu\ Kasaba -autoplay -shotdir <klasör> -autotime 400 -autospeed 4 -screen-fullscreen 0 -screen-width 450 -screen-height 900`
  (tablet için `-screen-width 1024 -screen-height 768`). v0.4'te bot 25/25 açılışı ~1700 oyun saniyesinde (~28 dk) bitiriyor, seviye 10'a çıkıyor, ~29 görev alıyor, trenleri dolduruyor. İlk tren gelince kamerayı istasyona çevirip `station` görüntüsü alır. Tüm açılışlardan sonra geliştirme ve kozmetik alır, panelleri fotoğraflar, prestij yapar ve yeni kasabada 200 sn daha oynar (PASS şartı: yıldız > 0, yeni turda en az 2 açılış).

## Kod haritası
- `Core/Shop.cs`: geliştirme seviyeleri, kozmetikler, prestij.
- `Core/Economy.cs`: Unity'siz kurallar ve kayıt (`SaveState`, PlayerPrefs'te JSON). `Core/Progression.cs`: seviye/XP, görevler, tren siparişleri.
- `Game/World.cs`: kasabanın yerleşimi, müşteri doğurma, açılışlar, kayıt.
- `Game/Stations.cs`: `Zone`, `Tray`, `Source` (fıçı/kazan/maden/dere), `Forge`, `Counter`, `Bank`, `TrashBin`, `Register`, `MoneyPile`, `UnlockZone`.
- `Game/Actors.cs`: `Player` (ata biner), `Customer`, `Apprentice`, `Bandit`, `Stagecoach`. `Game/Item.cs`: uçan eşyalar ve kucak yığını.
- `Game/Expansion.cs`: `Terrace`/`Table`, `Stable`/`Stall`/`Rider`, `Deputy`. `Game/Railway.cs`: istasyon, `Train`, sipariş tahtası.
- `Game/Hud.Progress.cs`: seviye çubuğu, görev kartları, tren kartı, seviye afişi. `Game/Hud.Shop.cs`: Geliştir/Dükkân/Efsane panelleri.
- `Game/World.Shop.cs`: satın alma, görünüm (yeniden boyama + süsler), prestij (sahne yeniden yüklenir).
- `Game/Models.cs`: modeller. `Game/Shapes.cs`: yuvarlak mesh, doku, malzeme. `Game/FX.cs`: parçacıklar + post-processing.
- `Game/Hud.cs`: arayüz + rehber. `Game/Systems.cs`: joystick, kamera, ses.
- `Game/AutoPlay.cs`: test botu.

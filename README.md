# Şişede Galaksi

Bir damla cam şişeye düşüyor, içinde bir galaksi doğuyor ve yıldızlar şişenin ağzından taşıyor.

Python, NumPy ve Pygame ile yazılmış 3D bir parçacık animasyonu. Hazır 3D modeli veya görsel kullanılmadı, sahnedeki her şey kodla çizilen noktalardan oluşuyor.

![Şişede Galaksi animasyonu](galaksi%20gif.gif)

## Kurulum

```
python -m pip install -r requirements.txt
```

## Çalıştırma

```
python galaksi.py
```

- **Boşluk tuşu:** animasyonu baştan başlatır
- **Pencereyi kapatma düğmesi:** programdan çıkar

## Nasıl çalışıyor?

- **3D görünüm:** Her noktanın x, y, z konumu var. `ciz` fonksiyonu bunları perspektif hesabıyla ekrana yerleştiriyor.
- **Cam şişe:** Yüzeye serpilen noktalar kenarlara doğru parlaklaşıyor, bu da cam hissi veriyor.
- **Galaksi:** 45.000 yıldız üç sarmal kola dağılıyor ve merkezden dışa doğru açılıyor.
- **Gezegenler:** Üç küçük küre, farklı hızlarda galaksinin üstünde dönüyor.
- **Taşan yıldızlar:** 22.000 yıldız şişenin boynundan yükselip dışarı yayılıyor.
- **Parlama:** Görüntü küçültülüp büyütülerek bulanıklaştırılıyor ve asıl görüntünün üstüne ekleniyor.

## Kullanılanlar

- Python 3.12
- NumPy
- Pygame

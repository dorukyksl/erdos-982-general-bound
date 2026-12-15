# Lean 4 kapsamı ve sayısal belgenin yapısı

15 Aralık 2026 · [Gerçel cebir](Numbers57.lean) · [Tamsayı denetleyicisi ve belge](Grid57.lean) · [Derleme kaydı](lean.log) · [Sürücü](lean.py)

**(d)** Lean 4.36.0 ve Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 kullanıldı. Numbers57 için 16 teoremin her birinde yalnız propext, Classical.choice ve Quot.sound görülüyor. Grid57.allCells için yalnız propext var. İkinci dosya temel Lean ile derlenebilir ve karar hesabında doğrudan çekirdek indirgemesi kullanır. İki dosyada da sorry veya native_decide yok.

## 1. Doğrudan çekirdeğin yeniden hesapladığı bölüm

[İspat §6](ISPAT.md) içindeki [ağaç](agac.json) Grid57.lean içindeki certificate değerine gömülüdür. Toplu sürücü iki ifadenin eşleştiğini kontrol eder. Grid57.allCells, checkTree root certificate değerinin true olduğunu kanıtlar.

* Ölçek $I=10^5\cdot2^{22}$. Dört koordinat $I$ ile çarpılmış tamsayılardır. Beş başlangıç köşesi dosyada root olarak tanımlı. Her düğümde indislerin geçerliliği, sırası ve dört ortalamanın da tam orta nokta olması denetlenir. İki çocuğu da kontrol etmeden true verilemez.
* Her yaprakta ağırlıkların negatif olmaması ve toplamlarının pozitif olması gerekir. İlk ifade kullanılacaksa beş köşede de $l\le u_0+e$ kontrol edilir.
* Kübik katsayılarda r, j ve cb sırasıyla $4IR$, $2I(1.5l-u_0-e)_+$ ve $2I(a-3e-l/2+5q/2)$'dir. M, iki doğrusal formun $2RP-P^2$ için simetrik katsayısının $16I^2$ katıdır. pair ile sym tamsayı işlemleriyle açık hesap yapar. $s$ yapraktaki üç tamsayı ağırlığın toplamı ise good içindeki karşılaştırılan sayı, normalize edilmiş simetrik katsayının $6\cdot640 I^3 s$ katıdır. Örneğin $138\cdot2\cdot16=2\cdot640\cdot(69/20)$ eşitliği kare katkısındaki çarpanı açıklar.
* checker ilk indisi, middle ikinci indisi ve List.all son indisi kalan son aralıktan seçer. Tekrarlı indisler dahil yaprak başına 35, toplam 7.070 işaret denetlenir.

## 2. Gerçel eşitsizlikler

* small ve gap, küçük boyut geçişinin cebirini ve dış karşılaştırma girdisinden destek oranının üst sınırını verir.
* cutSquare, displaced, transfer ve baseCombined ile (5)'teki kare hesabı ve sonlu $n$ düzeltmesi kontrol edilir.
* improve, cutLoss, ledger, bothCuts, signs, tangent ile iki kesimin kareye tamamlanması, (9)–(11) açılımları ve işaretleri, kübiği alttan sınırlamak için gereken sayısal eşitsizlikler denetlenir.
* shortY, shortX, shortGap kısa koldaki üç son cebir adımını, circleCompression ise uzun koldaki $0.09$ üst sınırına götüren cebiri içerir.

## 3. Sınır

**(c)** Her iki Lean dosyası ayrı ayrı doğrulanmış bileşenlerdir. Dışbükey çokgenlerin bu eşitsizlikleri sağladığı, kiriş kayıtlarının çakışmadığı, eşitlik sınıflarının sayım biçimi, ağaçtaki Bool denetiminden gerçel eşitsizlik sonucuna geçişin genel doğruluk teoremi ve bütün bileşenlerin tek teoremde bağlanması Lean'de yazılmadı. Bunların matematiksel açıklamaları yazılı ispatta yer alıyor. %41,41'in tamamı Lean ile doğrulandı denemez.

## 4. Tekrar

Komutlar ve denetim kapsamı

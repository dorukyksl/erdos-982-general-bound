# Üç değişkenli kutularla her boyut için %41,41

15 Aralık 2026 · Tur 57i

**(a,c)** Düzlemde sıkı dışbükey konumdaki $n\ge3$ noktada $K$, tek köşeden görülebilen en büyük farklı pozitif Öklid uzaklığı sayısı olsun. Yazılı ispat adayı
$$
                 K\ge\left\lceil 4141n/10000-1/2\right\rceil .
$$
**(b)** Geometri, yakınlık, destekler, $X\ge Y\ge Z$ açıları, $u,h,w,v_i,t_i,d_i,\ell_i$ sayıları için [iki kesim](KESIM.md), dış çiftlerin tek hakkı ve başlangıç eşitsizlikleri için [56b §§1–3](../paralel56b/DIS.md) kullanılıyor. Bu yöntem diğer tur 57 ispatındaki simpleks belgesine dayanmaz.

## 1. İlk sınırlar

$c=0.4141$, $x=0.4074$, $m=1-2x=0.1852$. Tüm sonlu ondalıklar tam kesir. $n=3$ doğrudan ve $4\le n<40$ için [beşte iki](../paralel42_uclu/ISPAT.md) ile tamsayılık yeter. Aksine $n\ge40$ ve $2n/5\le K<cn-1/2$ olsun. Karşılıklı iki temas varsa yarı sonucu geçerlidir. Geriye merkezi içeren dar açılı temas üçgeni kalır.

Desteklerin yakın sayılarını $n$'ye bölerek $H,H_Y,H_Z$ yazın. 56b (2) ile hepsi $x$'ten küçüktür. Nitekim oran $T\ge x$ olsaydı dış sayı $(1-T)n<2K$ olurdu ve
$$
 B(T)=(1-c-T/2)^2+(1-2c)^2-(1-T)^2/2
$$
için $B(T)\le0$ gerekirdi. Oysa $T\le(2K+1)/n<2c$, $B'(T)=c-T/2>0$ ve $B(x)=47/10^7$. Her desteğin dış sayısı $K$'den büyüktür. $U=u/n$, $W=w/n$, $q=x-H_Y$ ve $D$ hem $Y$ hem $Z$ yakını olanların oranı olsun. Örtme ile
$$
 U=1-H_Y-H_Z+D\ge m+q+D.
$$

$Y$'nin seçili bir kolundaki yakın sayısı $t$, $\delta=(2t+1)/n-H_Y$. $q\le s:=0.238-m=0.0528$ ise $H_Y>1/5$, dolayısıyla dış sayı $2K$'den küçük. 56b (3) ve $-B(H_Y)\le q(c-x/2+q/4)$ ile
$$
 \tfrac34\delta^2\le s(c-x/2+s/4)<\tfrac34(1-2c)^2.
$$
Böylece 56b (2)'de ikinci düzeyde iki kare de kesilmez, $\delta^2$ katsayısı $5/4$ olur.

### Yarım yarıçapın iki düzeyi

Seçili kolda ilk $v=t-nP$ etiketin yarıçapı $b_Y/2$'den küçük olsun. $i$'inci böyle merkezden dışta görülmeyen en az $\max(i,t-i)$ boy vardır. 56b §3'teki birinci düzey fazlası, $n^2$'ye bölünce en az
$$
                 (H_Y/4+\delta/4-P-1/(4n))_+^2 .
$$
İkinci **merkez** düzeyinde $a=(H_Y-(1-2c)-1/n)/2$ alın. $K$ yerine üst sınırını koymak aşağıdaki pozitif farkı küçültür. Satır katkısı $y=i/n$ için $2[(y-a)_+-(t/n-y-a)_+]_+$. Artan fonksiyonun sağ uç toplamı integrali karşılar. $r=t/n$ dersek integral
$$
 \int_0^{(r-P)_+}2[(y-a)_+-(r-y-a)_+]_+\,dy
 \ge (r-P-a)_+^2-2(r/2-a)_+^2.
$$
$r-P\le r/2$ halinde sağ taraf pozitif olamaz. Diğer halde $r/2$'den başlayıp doğrudan integre edin. $r-y$ değişkenine geçince integralin $r$ ile azalmadığı görülür. Bu yüzden $\delta$ yerine $\delta_0=\min(0,\delta)$ koyabiliriz. $H_Y\ge x-s>2(1-2c)$ ile ikinci düzey ek en az
$$
              ((1-2c)/2-P+\delta_0/2)_+^2-1/(8n^2)
$$
olur. İlk düzeyde $1/(4n)$'yi silmenin kaybı, $\delta_0$ kullanılırsa, en çok $x/(8n)$. İki kaybı 56b (3)'ün $(1-H_Y)/(2n)$ terimi öder. Sonuçta $q\le s$ için
$$
 q(c-x/2+q/4)\ge\tfrac54\delta_0^2+
 (H_Y/4-P+\delta_0/4)_+^2+((1-2c)/2-P+\delta_0/2)_+^2.       \tag{1}
$$
İkinci düzeydeki ek yalnız merkezlerde alındı. Açık kenarların önceki bütçesine dokunulmadı.

## 2. X aralığında kesim düzeltmesi

$X$'te $a$ etiketli bir baş aralık için $T=a/n$, $d=H-T$, dışarıda kalan iki yakın parça boyu $nL,nM$ ve $L+M=d$ olsun. [İki kesim §1](KESIM.md) ile aralık $U$ veya $V$ olunca geri ve karşı kayıtlar çakışmaz. Destekte en az $(h-1)/2$ ekleyin. Kesimsiz toplam $(a^2+nd-1)/2$. Bunun üstüne en az $n^2G$ eklenebiliyorsa 56b (5)'teki dış hakların aynı açılımı
$$
\begin{aligned}
0&\ge f(T,d)+(L-M)^2/4+5G+(3H+T-1/2)/n-7/(4n^2),\\
f(T,d)&=c^2-2c+1/2+(2-3c)T+(c-3T)d-d^2/4 .
\end{aligned}                                                    \tag{2}
$$
Burada $G$ negatif de olabilir.

Simetrik kesimde $k=\lfloor(nd-1)_+/2\rfloor$, aralıktaki iki kol boyları $a_1,a_2$, $r_i=(k-a_i)_+$. [55b (6)](../paralel55b/DIS.md) ile kesimsiz artışa eklenen $k(nd-k-2)\ge n^2d^2/4-nd$ tutarından kesimler kısalınca kayıp
$$
 r_1(nL-a_2-1)+r_2(nM-a_1-1)-r_1r_2.
$$
$r_1\ge r_2$ ise bu en çok $r_1(nd-a_2-1)$ eder. Pozitif olduğunda çarpan toplamı $k+nd-a\le n(1.5d-T)$ olur. Öbür sıra simetrik. Böylece iki kesim de kısalsa dahi (2)'de
$$
          G=d^2/4-d/n-(1.5d-T)_+^2/4                             \tag{3}
$$
alınabilir.

## 3. YZ kolunun bütünü korunuyorsa

$YZ$ kolundaki tüm $Y$-özellerde yarıçap $b_Y/2$'den küçük olsun. $U\le0.238$ varsayımıyla $q+D\le s$. (1)'de $P=D$ alın. $A=(x-s-3D)/4$, $C=(1-2c)/2-D$. Sağ tarafı $H_Y\ge x-s+D$ ile aşağıdan sınırlayıp $\delta_0$'da enazlayınca
$$
 (s-D)(c-x/2+(s-D)/4)\ge A^2+C^2-\tfrac{16}{25}(A/4+C/2)^2
$$
gerekir. Enazlayan $-16(A/4+C/2)/25$ noktasında her iki parantez pozitif, fonksiyon dışbükeydir. Sağ eksi solun baş katsayısı pozitif, ayıracı negatiftir. Çelişki $U>0.238$ verir.

(2)–(3)'ü $T=U$ ile uygulayın. $f(U,H-U)+5(H-U)^2/4$ ifadesinin sabit $H$'de $U$ türevi $2-4c+8U-5H>0$. $b=0.238$ yazıp $U=b$ alarak $H$'de kare tamamlayınca kayıp dahil alt sınır
$$
 c^2-2c+1/2+(2-4c)b+4b^2-(5b-c)^2/4-5(1.5x-2.5b)_+^2/4>0.
$$
Kalan $(6U-2H-1/2)/n-7/(4n^2)$ de pozitiftir. Bu kol kapanır.

## 4. YZ kolunda uzun özel yarıçap varsa

[İki kesim §2](KESIM.md) geçerlidir. Şimdi $L=\ell_1/n$, $M=\ell_2/n$, $l=L+M=H-W$, $e=W-U$. Oradaki $s$ harfiyle sayılan $Y$ yarım yarıçaplı son hedef sayısına burada $j$ diyelim. $P=(d_1-j)/n$ ve $z=(P-e)_+$. Böylece $0\le z\le L-j/n\le L$. $YX$ kolu için (1)'in birinci düzeyi kullanılabilir. $A=(x/4-P)_+$ ile
$$
             q\ge 3.5 A^2 .
$$
Gerçekten aksi halde $q<3.5(x/4)^2<s$. $A>0$ ve $A-q/4>0$ iken (1) sağ tarafı en az $20(A-q/4)^2/21$ olur. Fakat
$$
 (20/21)(1-3.5x/16)^2>3.5(c-x/2+3.5x^2/64).
$$
Böylece $P\le e+z$ ve
$$
      U\ge m+3.5(x/4-e-z)_+^2.                                  \tag{4}
$$

### Üç değişken için tek alt sınır

$U$ aralığı için (2)'deki $G$'ye [iki kesim §3](KESIM.md) uygulanır. Bir koldaki $0\le k\le v_i$ tamsayı kesimi için $B\le v_i$ ise
$$
 \max k(B-1-k)\ge (B-1)_+^2/4-1/4.
$$
Sürekli tepe noktasına en yakın tamsayıyı almak yeter. Aşağıdaki bütün kazançlarda ortak hata olarak $l/n+1/(4n^2)$ çıkaracağız.

* Her iki kolda da en az $nz$ ek kayıt vardır. Kesim yapmadan $(U-1/n)z$ elde edilir. $z/n$ kaybını ortak hata karşılar.
* Sırasıyla $nL,nM$ ek kayıtları seçin. $b=|v_1-v_2|/n$ iken başlangıç en az $(U-1/n)l/2-b|L-M|/2$. Özel sayısı büyük olan kolda $B=nb$ alınabilir. Kesimle gelen $(b-1/n)_+^2/4-1/(4n^2)$ terimini ekleyip kare tamamlayınca $Ul/2-(L-M)^2/4$ elde edilir. Atılan hata en çok $(l+|L-M|)/(2n)+1/(4n^2)$.
* $M<z$ ise $nL,nz$ ek kayıtları seçin. $b=(v_2-v_1)/n$ için başlangıç $(U-1/n)(L+z)/2-b(L-z)/2$. İkinci kolda $B=n(b-z+M)\le v_2$ alınabilir. İkinci koldaki fazladan $n(z-M)$ kayıt, ileri kayıtları seçince kaybedilebildiğinden bu çıkarma gereklidir. Kare tamamlayınca
$$
             U(L+z)/2-(L-z)^2/4-(L-z)(z-M)/2
$$
alınır. Hata en çok $L/n+1/(4n^2)$.

$z\le l/2$ ve $M\ge z$ ise $L,M\ge z$ olduğundan ikinci alt sınırda $|L-M|\le l-2z$. $z\le l/2$ ve $M<z$ ise son alt sınır $M=l-L$ yazılınca $L$'de içbükeydir. $[l-z,l]$ aralığının iki ucunu alın. $z>l/2$ için zaten $Uz>Ul/2$. Sonuç
$$
 G\ge g(U,l,z)-l/n-1/(4n^2),\qquad
 g(U,l,z)=\max\left(Uz,\min\left(\frac{Ul}2-(l/2-z)_+^2,
 \frac{U(l+z)}2-\frac{l^2-z^2}4\right)\right).
$$

### Denetlenecek zorunlu eşitsizlikler

$R(a,b)=\min(0,a/40-b/1600)$ yazın. $b\ge0$, $n\ge40$ için $a/n-b/n^2\ge R(a,b)$, çünkü $1/n$ değişkeninde içbükeydir. Şunları tanımlayın.
$$
\begin{aligned}
 V_* &= f(W,l)+5l^2/4-5(1.5l-W)_+^2/4+R(4W-2l-1/2,7/4),\\
 U_* &= f(U,e+l)+R(4U+3e-2l-1/2,3).
\end{aligned}
$$
(2)–(3) önce $T=W$ iken $V_*+(L-M)^2/4\le0$ verir. Sonra $T=U$ iken kendi iki dış parçasının kare farkını atarak $U_*+5g\le0$ elde edilir. Ayrıca $U$ aralığında ikinci kazancı ayrı kullanarak $U_*+5Ul/2-5(L-M)^2/4\le0$ bulunur. Bu son eşitsizliği ilk eşitsizliğin beş katıyla toplayabiliriz. İki ayrı zorunlu eşitsizliği birleştiriyoruz. Aynı bütçenin olaylarını tekrar harcamıyoruz. Dolayısıyla
$$
 \boxed{V_*\le0,\qquad U_*+5g\le0,\qquad U_*+5Ul/2+5V_*\le0.}       \tag{5}
$$
$e,l,z$ sabitken $U$ yerine (4)'ün sağ tarafı alınabilir. Gerçekten $W=U+e$ ve $f(T,d)$ ifadesinin $T$ türevi $2-3c-3d\ge 2-3c-3(x-m)>0$. Diğer bütün terimler de $U$ arttığında azalmaz.

## 5. Tam aritmetik ile kutu ispatı

**(d)** [Sürücü](tekrar.py) · [tamsayı hesabı](kare.py) · [kesirli hesap](kesir.py) · [sonuçlar](denetim.log)

    python3 -B outputs/paralel57i/tekrar.py

$0\le z\le l$, $e\ge0$, $U+e+l\le x$ ve $x-m<1/4$ olduğundan $[0,1/4]^3$ yeter. Her kapalı kutuda (4)'te $e,z$ üst uçları kullanılarak bir $U$ alt sınırı, buna $e$ alt ucu eklenerek $W$ alt sınırı bulunur. $z\le l$ veya $U+e+l\le x$ sağlanamıyorsa kutu elenir. $l$ üst ucu $x-W_{\min}$, $e+l$ üst ucu $x-U_{\min}$ ile kısaltılabilir. $f$ fonksiyonu ikinci değişkeninde azalır çünkü $c-3m<0$. $R$ terimlerinde ilk değişkenin alt sınırı kullanılır. (5)'teki üç ifadenin birinin alt sınırı pozitif olursa bütün kutu elenir.

* [İlk yöntem](kare.py) her koordinatı $10^4\cdot2^{24}$ ile ölçekler, (4)'te aşağı yuvarlar. $V_*$ içindeki $5l^2/4$ için alt uç, negatif kareler için üst sınır kullanılır. $g$'de her terim kendi işaretine göre alt veya üst uçla sınırlanır. Başarısız bir kutunun üç kenarı da yarıya bölünür. Her bölmenin tamsayılığı kontrol edilir.
* [İkinci yöntem](kesir.py) doğrudan kesirlerle en uzun tek kenarı böler. $V_*$ içinde $f(W_{\min},l)+5l^2/4$ ikinci derecesi aralık üzerinde tam enazlanır. $g$ içindeki iki seçenek de $z$ ile artar ve $l$ değişkeninde içbükeydir. $z$ alt ucu ve $l$'nin iki ucu yeter. Bu yöntemde koşulların denenme sırası da farklıdır.

İki yöntemde de tüm yapraklar elendi ve yaprak hacimlerinin toplamı $1/64$ bulundu. $B(x)$, ikinci destekteki kareler, $0.238$ dalı ve küçük $n$ işaretleri de iki ayrı hesapla denetlendi. (5) imkânsız olduğundan ikinci dal da kapanır ve istenen sınır çıkar. $\square$

**(c)** İki hesap aynı yazılı geometrik ispatı kullanır. Kodların doğruladığı kısım aritmetik ve tüm gerçek parametre kutusunun elenmesidir. Lean veya dış hakem doğrulaması yoktur. Genel %42 ve yarı ispatı bu sonuçtan çıkmaz.

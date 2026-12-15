# İkinci desteğin tek korumalı kolu %41,4882 için yeterli

Tur 57 H · 15 Aralık 2026 · Yazılı ispat adayı

**(a)** Sıkı dışbükey düzlem konumundaki $n\ge3$ noktada $K$ bir köşeden öbürlerine görülen en büyük farklı pozitif Öklid uzaklığı sayısı olsun. En küçük çevreleyen diskte karşılıklı temas çifti varsa yarı sonucu geçerlidir. Öbür durumda çevrel merkezi içinde tutan bir dar açılı temas üçgeni seçin. Açı ve köşe adları $X\ge Y\ge Z$, yükseklikler $b_P$ olsun. Bir köşe $P$'ye uzaklığı $b_P$'den kesin küçükse $P$'ye yakın, yalnız $P$'ye yakınsa $P$'ye özel olsun.

**Koşullu teorem.** Üçüncü desteği taşımayan $YZ$ yayındaki her $Y$-özel $q$ için $|Yq|<b_Y/2$ ise
$$
          K\ge\left\lceil0.414882n-\tfrac12\right\rceil .
$$
Aynı sonuç karşı yönde $ZY$ yayındaki her $Z$-özel $q$ için $|Zq|<b_Z/2$ koşuluyla da çıkar. Bu iki koşuldan biri yeterlidir. Aslında bu özel merkezlerde $Y$'ye doğru gerideki uzaklıkların $Y$-dış hedeflere giden uzaklıklardan ayrı olması yeter. $YX$ kolunda geriye dönük ek ücret gerekmiyor.

**(b)** Yeni bir adlı dış teorem öncülü yoktur. [56 B §§1–2](../paralel56b/DIS.md), [55 B §§1–5](../paralel55b/DIS.md) ve bu metinlerdeki temel geometrik lemalara dayanıyoruz. **(c)** Koşulun sağlanmadığı dal ve genel yarı problemi bu sonuçla çözülmedi. Yazılı ispat dış hakem veya Lean doğrulamasından geçmedi.

## 1. Dış haklar hesabında iki düzeyi birlikte güçlendirme

Sonlu ondalıkların tümü tam kesirdir. $c=0.414882$, $x=0.412773$. $3\le n\le33$ için $n=3$ doğrudan, diğerleri [komşu sıraları](../paralel42_uclu/ISPAT.md) ile $K\ge2n/5$ sayesinde çıkar. $n\ge34$ ve $2n/5\le K<cn-1/2$ varsayalım.

Bir destek $P$ için yakın sayısı $h=1+t+t'$, $H=h/n$, dış sayısı $b=n-h$, kol farkı $\delta=|t-t'|/n$. Bir kolda ilk $t$ köşe yakındır. $q_0=P$, diğerleri $q_1,\ldots,q_t$ olsun. Dış hedeflere giden farklı uzunluk sayısı $a_i\le K-(t-i)$. Bu, kolun ileri yakın hedeflerinin dıştan ayrılmasıyla gelir. $b<2K$ ise [56 B (2)–(3)](../paralel56b/DIS.md) ile
$$
 0\ge B(H)+(1-H)/(2n)+3\delta^2/4,\qquad
 B(H)=(1-c-H/2)^2+(1-2c)^2-(1-H)^2/2.                  \tag{1}
$$
$H\ge x$ halinde $b<2K$. Oysa $H\le(2K+1)/n<2c$, $B'(H)=c-H/2>0$ ve $B(x)=0.00000007002375$. Dolayısıyla her destekte $H<x$, özellikle $b>K$. $|\delta|<1-2c$ ve $b<2K$ halinde (1)'deki $3/4$ katsayısı $5/4$ olur, çünkü iki koldaki ikinci karelerde pozitif kısım alınırken ikisi de korunur.

Şimdi $b<2K$ ve ilk $v\le t$ konumda $a_i\le K-\max(i,t-i)$ olsun. Teoremin kolunda bu, üçgen eşitsizliği ve geriye uzaklıkların sıkı artmasıyla sağlanır. $r_i=|Pq_i|<b_P/2$ ise geri uzaklıkların en büyüğü $r_i$, dışa gidenlerin en küçüğü en az $b_P-r_i$.

$$
 V=\frac{(v-t/2)_+}{n},\qquad A=\frac{b-2K+t}{2n}.
$$
(1)'in sağ tarafına, $5/4$ sürümü dahil, şu miktar eklenebilir.
$$
 V^2+2\big[(A+V)_+^2+(A-V)_+^2-2A_+^2\big]
 \ \ge\ V^2+2\min(V,(A+V)_+)^2.                         \tag{2}
$$

**İspat.** [55 B §§2–3](../paralel55b/DIS.md) her dış hedef çifti için yakın bloğunu içeren açık yayda bir hak sayar. Kullandığı üç katkı, yakın merkezlerde $b-a_i$ ve $(b-2a_i)_+$, aradaki açık kenarlarda $(b+1-a_{i-1}-a_i)_+$ alt sınırlarıdır. Dış merkezlerin kendi payı değişmeyecek. Birinci düzeyde $b>K$ sayesinde $\sum_{i=1}^v(2i-t)_+\ge n^2V^2$ eklenir.

İkinci düzeyde $[0,v]$ üzerinde $m(s)=\max(s,t-s)$, $[v,t]$ üzerinde $m(s)=t-s$ alın. Ortak $v$ noktasında her parçanın kendi uç değeri kullanılır. Her birim aralıkta $f(s)=(b-2K+2m(s))_+$ dışbükeydir. Sağ uçtaki merkezden $f(i)$, o aralığın açık kenarından $f(i-1)$ alınabilir. Çünkü $m(i)\ge m(i-1)-1$ ve iki uç da kendi alt sınırını sağlar. Toplamları aralık integralinin en az iki katıdır. Başlangıç merkezinin bu düzeydeki payını kullanmıyoruz. Eski ikinci düzey ve açık kenar alt sınırı aynı çift integralde sürekli $m(s)=t-s$ seçimine karşılık geliyordu. Böylece artış $s=t/2+ny$ dönüşümüyle
$$
  4n^2\int_0^V[(A+y)_+-(A-y)_+]\,dy
    =2n^2[(A+V)_+^2+(A-V)_+^2-2A_+^2].
$$
$A\le0$ ise köşeli ayraç $(A+V)_+^2$. $0<A<V$ ise $V^2+2AV-A^2\ge V^2$, $A\ge V$ ise $2V^2$. Bu (2)'yi kanıtlar.

## 2. Birinci desteğin özel sayısını önce aşağıdan sınırlamak

$U=u/n$ yalnız $X$'e yakınların oranı, $X$ dahil. $z=d_{YZ}/n$ hem $Y$ hem $Z$'ye yakınların oranı. Her etiket en az bir desteğe yakındır ve üçüne birden yakın olamaz. Böylece $U=1-H_Y-H_Z+z$. Şimdi
$$
 u_0=0.23876,\quad a=1-x-u_0=0.348467,\qquad p=0.0358 .
$$
$U\le u_0$ varsayalım. $H=H_Y$ için $a<H<x$ ve $0\le z<H-a$. Bu yüzden $b<2K$. (1) ile $3\delta^2/4\le-B(H)<-B(a)=0.01444125700825$, dolayısıyla $\delta<0.14<1-2c$. (1)'in $5/4$ sürümünü kullanabiliriz.

$t$ bu defa $YZ$ kolundaki $Y$-yakın sayısı, $v=t-nz$ ilk özel konumların sayısı. $t/n\ge(H-1/n-\delta)/2$. Yazalım
$$
 R=a-3H/4-\delta/4>0.003887,\qquad S=a+1/2-c-H-\delta/2.
$$
$R\ge S$ çünkü $H\ge a>2(1-2c)$. Ayrıca
$$
 V\ge R-1/(4n),\qquad A+V\ge (b-2K+2t)/(2n)-z\ge S .
$$
Burada $K<cn-1/2$ düzeltmesi $t$ içindeki bir etiketin kaybını siler. Buna göre $V^2\ge R^2-R/(2n)$ ve $\min(V,(A+V)_+)\ge(S-1/(4n))_+$. Her $y$ için $2y_+^2\ge4py-2p^2$. $R\le a/4$ ile $(1-H)/2-R/2-p>(1-x)/2-a/8-p>0.214$. Böylece (1) ve (2)
$$
 0>B(H)+5\delta^2/4+R^2+4pS-2p^2                             \tag{3}
$$
gerektirir. Oysa $L=H-0.377824$, $M=\delta-0.039676$ konunca sağ taraf
$$
 0.000001459864+\tfrac5{16}(L+3M/5)^2+\tfrac65 M^2 .
$$
Çelişkiyle $U>u_0$ elde edilir. Bu bölümde $Y$ ve $Z$ yer değiştirirse hiçbir açı karşılaştırması gerekmez. Böylece öteki yöndeki koruma da aynı sonucu verir.

## 3. En büyük açıdaki iki kol

Artık $H=H_X$. İki kolda $t_i$ yakın, ilk $v_i$ tanesi yalnız $X$'e yakın, $d_i=t_i-v_i$, $D=(d_1-d_2)/(2n)$ ve $d=d_1+d_2=n(H-U)$. Özellikle $d<u$ çünkü $H<x<2u_0$. Bu nokta kanıtlanana kadar iki kol kesimini kullanmadık.

[56 B §2 (5)](../paralel56b/DIS.md) hesabı $K<cn-1/2$, $b>K$, $d<u$ ile
$$
 0\ge n^2[F(H,U)+D^2]-5J+n(-2H-1/2+6U)-7/4,
$$
$$
 F(H,U)=H^2+cH-5HU+c^2-2c+1/2+(2-4c)U+4U^2.
$$
Buradaki $J$ kısalan kesim bedelidir. $k=\lfloor(d-1)_+/2\rfloor$ iki kolun özel sayısını birlikte aşamaz. Örneğin $v_1<k$ ve $J=(k-v_1)(d_1-v_2-1)>0$ ise iki çarpanın toplamı $k+d_1-u\le3d/2-u$, ayrıca $d_1>u-v_1>u-d/2$. Böylece
$$
  D^2-5J/n^2>(2u_0-x)^2-\tfrac54(3x/2-5u_0/2)^2>0.0035 .
$$
Öbür kısa kol için $|D|$ aynı alt sınırı sağlar. $J=0$ ise bu katkı zaten negatif olamaz.

Doğrusal kalan $n(-2H-1/2+6U)-7/4>0.107014n-7/4>0$. Ancak şimdi $\partial_U F\ge2-4c-5x+8u_0=0.186687>0$ kullanılır. Son olarak
$$
 F(H,U)>F(H,u_0)=(H-0.389459)^2+0.000001206363>0 .
$$
Bu çelişki koşullu teoremi verir. $\square$

## 4. Denetim

**(d)** [Sürücü](tekrar.py), [simgesel ve doğrudan hesap](ilk.py), [kesirli ve kapalı toplam hesabı](ikinci.py), [kayıt](denetim.log). Çalıştırma komutu `python3 -B outputs/paralel57h/tekrar.py`.

* İlk program dış hakların asıl toplamını simgesel olarak açıp iki ikinci derecenin minimumunu türevle bulur. İkinci program sonlu kesirlerden katsayıları yeniden kurup determinantla kontrol eder. (3)'ün minimumu $182483/125000000000$, son tek değişkenli karenin minimumu $1206363/10^{12}$.
* $0\le v\le t\le50$, $1\le2K-b\le2t+2$ için 91.052 konum düzeninde ilk program her birim aralığın iki uç ücretini açıkça hesaplar. İkincisi aritmetik dizileri kapalı formda toplar ve integrali işaret bölgelerine ayırır. İkinci düzeyin ek integrali 32.500 düzende pozitif, ikiyle ölçeklenmiş toplam artış 23.250.305. İki uç ücretinin toplamı 99.719.685, birinci düzeyde doğrudan ek toplam 6.477.120.
* Bu sonlu testler eşitsizliklerin genel ispatı yerine kullanılmadı. Seçilen katsayı kesin alt sınırdır, en büyük mümkün katsayı olduğu iddia edilmiyor.

## 5. Özel bir uzun yarıçapın sayısal zorunluluğu

**(a)** Artık $YZ$ yayının korunduğunu varsaymıyoruz. $0\le e\le0.002$ ve $K<cn-1/2$ olsun. Aşağıda
$$
 c=0.414-e,\quad x=0.4067-6.9e,\quad u_0=0.234-4.7e,\quad
 a=0.3429-6.3e,\quad p=0.037
$$
alıyoruz. Her destekte $H<x$, birinci destekte $U<u_0$. Bir desteğin herhangi bir kolunda $a_i\le K-\max(i,t-i)$ özelliği ilk $v$ konumda sağlanıyorsa öteki kolun yakın sayısı $t'$ ile
$$
                     \frac{1+v+t'}n<a.                                    \tag{4}
$$
Özellikle $YZ$ yayındaki $|Yq|\ge b_Y/2$ koşullu $Y$-özel etiketlerin sayısı $W$ için
$$
                    \boxed{\ W/n>0.0164+17.9e.\ }                        \tag{5}
$$
Ayrıca $ZY$ yönündeki $|Zq|\ge b_Z/2$ koşullu $Z$-özel etiketlerin sayısı da aynı sınırı aşar. İki küme ayrıktır. Dolayısıyla $YZ$ yayının iç etiketlerinin $2(0.0164+17.9e)n$ tanesinden fazlası bu türdendir. Örneğin $c=0.414,0.413,0.4125,0.412$ için zorlanan oranlar sırayla $0.0164,0.0343,0.04325,0.0522$. Bu zorunlulukla [57 G'deki geometrik daralma](../paralel57g/ACI.md) birlikte kullanılabilir.

**İspat.** §1 yine $H<x$ verir. §3'te $U\ge u_0$ varsayımı çelişki için tek başına yeterlidir. Gerekli işaretler bütün aralıkta
$$
\begin{aligned}
 B(x)&>0.000002, &2u_0-x&>0.056, &3x-5u_0&>0.05,\\
 6u_0-2x-1/2&>0.061,& 2-4c+8u_0-5x&>0.18,\\
 (2u_0-x)^2-\tfrac54(3x/2-5u_0/2)^2&>0.002 ,\qquad&
 F((5u_0-c)/2,u_0)&>0.00003 .
\end{aligned}
$$
Her eşitsizlikte sol eksi sağ $f(e)$ ikinci veya daha düşük derecelidir. $e=0$ ve $0.002$ uç değerleri ile $f(0)+0.001f'(0)$ pozitiftir. Bu üç değer sırasıyla uç, uç ve orta Bernstein katsayılarıdır. Dolayısıyla $n\ge34$ için §3'ün hem $d<u$ koşulu hem doğrusal kalanı korunur.

(4)'ün aksine $H-(t-v)/n\ge a$ olsun. §2'de $z=(t-v)/n\le H-a$ kullanılır. $H\ge a$, $B(a)>-0.0147$, $R\ge a-3x/4-0.14/4>0.0006$, $(1-x)/2-a/8-p>0.21$ aynı üç işaret hesabıyla sağlanır. Artık $R\ge S$ varsayımı yapılmaz. $T=\min(R,S)$ ile (3)'ün yerine
$$
         0>B(H)+5\delta^2/4+R^2+4pT-2p^2
$$
gelir. Sağ taraf $T=R$ ve $T=S$ için iki ikinci derecenin küçüğüdür. Her birinin kareleri §2'deki aynı katsayılara sahiptir. Sırasıyla merkezleri
$$
 (1271/4000-14e,\ 2041/60000+4e/5),\qquad
 (1493/4000-14e,\ 2411/60000+4e/5)
$$
ve minimumları
$$
 \frac{173759}{120000000}-\frac{751}{1250}e-\frac{66}5e^2,
 \qquad \frac{19}{960000}+\frac{89}{2500}e-\frac{66}5e^2 .
$$
İki minimum da konkav ve her iki uçta pozitiftir. Böylece (4) çıkar.

$YZ$ kolunda $v=t-d_{YZ}-W$ başlangıcı korunur. (4) dolayısıyla $H_Y-z-W/n<a$, burada yeniden $z=d_{YZ}/n$. $U=1-H_Y-H_Z+z$ ve $H_Z<x$, $U<u_0$ ile $W/n>1-x-u_0-a$ istenendir. $Y$ ve $Z$ değiş tokuşuyla aynı hesap öteki yön için yürür. $\square$

**(d)** Aynı [sürücü](tekrar.py) bu bölümdeki bütün aralık işaretlerini de sınar. Birinci yöntem polinom türevlerinden, ikincisi uç ve orta nokta değerlerinden Bernstein katsayılarını bulur. Sonlu ızgaradan varsayımsal bir genelleme yapılmadı.

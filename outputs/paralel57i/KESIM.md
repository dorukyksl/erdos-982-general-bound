# İki kesimde karşı kolun veya ikinci desteğin zorunlu kazancı

15 Aralık 2026 · Tur 57i

**(a)** [56b](../paralel56b/DIS.md) ve [57g](../paralel57g/ACI.md) ile aynı gösterimi kullanalım. Sıkı dışbükey düzlem konumunda en küçük çevreleyen diskin üç teması $X\ge Y\ge Z$ dar açılarını versin. $b_P$ destek üçgeni yüksekliğidir. Yakınlık $|Pp|<b_P$, özellik yalnız $P$'ye yakınlık anlamına gelir. $X$'ten çıkan iki kol sırasıyla $XY,XZ$. $X$-yakınlar $h=1+t_1+t_2$ ve $X$-özeller kümesi $U$ için $u=1+v_1+v_2$. $X$'e uzaklığa $r$ diyelim. İki kolda $r<b_X/3$ etiketleri ve $X$ birlikte $V$, toplamları $w$. $X$-yakın olup $V$ dışında kalanların kol sayıları $\ell_i$. $X$-yakın olmayanlara dış hedef deniyor.

## 1. Daha büyük başlangıç aralığının kayıtları

[45. turun](../paralel45_sira/ISPAT.md) $r<|XR|/4$ koşulu $V$'de varsayılamaz. Bunun yerine [56a §2](../paralel56a/ORMAN.md) ve [55a §1](../paralel55a/IKIUC.md) yeterlidir. Her $p\in V$ kendi kolunun öbür ucu $R$ için $|Rp|>|XR|-b_X/3\ge2b_X/3>r_p$ sağlar. Dolayısıyla her uzunluk $d$ için $V$'deki $d$ kirişleri bir ormandır.

Aynı kol kirişini, $X$'e değenler dahil, büyük yarıçaplı uca kaydedin. Bir karşı kirişte $r_y\ge d$ ise $d\le\min(r_y,|Ry|)$. 55a'nın sıra lemasına göre öteki uç $p$ için $r_p<d$ ve karşı kolda tek $d$ komşusu $y$. Kirişi $p$'ye kaydedin. Öbür karşı $d$ kirişlerinin bütün uçlarında $r<d$ geçerlidir ve bu uçlara henüz $d$ kaydı verilmemiştir. Bu altormanı her bileşende bir kökten dışa yönlendirip her kirişi çocuğa yazın. Böylece tüm geri ve karşı kayıtlar kendi satırlarında farklıdır. Bütün bu uzunluklar $2b_X/3$'ten küçük ve bütün dış uzunluklar bundan büyüktür.

Dolayısıyla [55b §4](../paralel55b/DIS.md) ileri kayıt kesimi $u,v_i,d_i$ yerine $w,t_i-\ell_i,\ell_i$ ile geçerlidir. Kesimi kısaltan durumlar varsa doğrudan §3'teki genel formül kullanılabilir.

## 2. Birinci koldaki her son hedef iki hesaptan birine yarar

$YZ$ kolunda en az bir $Y$-özel etiketin $Y$ yarıçapı $b_Y/2$ veya daha büyük olsun. $q=\max_{p\in U}r_p/b_X$, $a=\sin Y\cos X/\sin Z$. 57g ile
$$
q<9/100,\qquad 0<a<59/200,\quad \cos X\le a,\quad
\sin^2Y\ge(1+a)/2,\quad q\le a^2/(1-a^2).
$$
Son eşitsizlik $q^2+2(1-a)q\le 2a^2/(1+a)$ sonucudur.

**İddia.** $XY$ kolunda $|Yy|\ge b_Y/2$ ise $r_y<(1-2q)b_X$. Aksine $k=1-2q$ alın. $|XY|=1$ ölçeğinde $b_X=\sin Y$, $b_Y=\sin X$ ve $\angle XyY\ge\pi-Z$. Ayrıca $Y\ge(\pi-X)/2\ge Z$ ile $\sin Y\cos Z\ge \sin X/2$. Böylece
$$
1\ge k^2\sin^2Y+\sin^2X/4+k\sin Y\sin X\cos Z
\ge k^2(1+a)/2+(1/4+k/2)(1-a^2).
$$
Sağ taraf $k$ ile artar, $a$'da içbükeydir. $a\le1/50$ olursa $q<1/100$ ve $k\ge49/50$ kullanın. $1/50\le a\le59/200$ için $k\ge41/50$ kullanın. Bu iki aralığın dört ucunda 1'in üstündeki farklar sırasıyla $1101/5000,57377/250000,133/50000,15177/400000$. Çelişki iddiayı kanıtlar.

$\ell_1$ etiketinden $|Yy|<b_Y/2$ sağlayanların sayısı $s$ olsun.

* [56b §3](../paralel56b/DIS.md) ile $YX$ kolundaki $Y$-özellerin tamamında geri koruma vardır. $s$ etiket de aynı korumayı sağlar. Bu yüzden $Y$'nin $X$ yönündeki yakın sayısı $t$ ve $d_1=t_1-v_1$ iken geri ek ücret en az $(t/2-d_1+s)_+^2$ olur. Yarıçap monotonluğu, bu sayıda korunan hedefin başlangıçtan itibaren alınabilmesini sağlar.
* Kalan $\ell_1-s$ etiket $y$ için $b_X/3\le r_y<(1-2q)b_X$. Her $p\in U$ ikinci kolda iken $2qb_X<|py|<(1-q)b_X$. Bu uzunluklar $U$ içindeki bütün uzunluklardan büyük ve dış hedeflerdekilerden küçüktür. Dahası $y$'ler ilerledikçe uzunluklar kesin artar. $X$ başlangıç ve $e$ daha sonraki $y'$'ye doğru $y$'den çıkan birim vektör olsun. $\angle Xyy'\ge\angle XyY\ge\pi-Z$ ile $y\cdot e\ge r_y\cos Z\ge b_X/6>r_p\ge p\cdot e$. Burada $Z\le60^\circ$. Kare farkı pozitiftir.

## 3. Her kesimde kalan ücret

$L_U$, özel merkezlerden dışta görülmeyen farklı pozitif uzunluk sayılarının toplamı olsun.
$$
 m_1=\ell_1,\qquad m_2=\max(\ell_2,\ell_1-s).
$$
Kendi kolundaki $\ell_i$ hedef $U$ içi kirişlerden daha uzun değerler verir, çünkü $1/3-q>2q$. Bunlar ileri yakın oldukları için dışta görülmez. §2 ikinci kolda öbür seçeneği verir. İki seçenek birbiriyle çakışabileceğinden yalnız büyüğünü alıyoruz. Her $0\le k_i\le v_i$ tamsayı kesimi için
$$
\begin{aligned}
 L_U\ \ge\ &\max(t_1,t_2)+\binom u2+v_1m_1+v_2m_2\\
 &+ k_1(t_1-m_1-v_2-k_1-1)+k_2(t_2-m_2-v_1-k_2-1)+k_1k_2.
\end{aligned}
$$
İlk $k_i$ satırda bütün kayıtlar kaldırılıp yalnız ileri yakınlar alınır. Kayıp geri kayıtlarda $k_i(k_i+1)/2$, ek kayıtlarda $k_i m_i$, karşı kirişlerde iki kol birlikte en fazla $k_1v_2+k_2v_1-k_1k_2$. Bu, istenen toplamı verir. $m_2>t_2$ olsa da ifade geçerlidir. Bu durumda $k_2=0$ seçmek mümkündür. §1'in $L_V$ hesabında formüle $u=w$, $v_i=t_i-\ell_i$, $m_i=0$ konur. İki $L$ aynı bütçeye toplanamaz, ayrı zorunlu eşitsizlikler verir.

**(b,c)** Yeni bir haricî teorem varsaymadık. Bu adım tek başına yeni bir genel katsayı ispatı değildir. Genel %42 ve yarı sorusu açıktır.

**(d)** [tekrar.py](tekrar.py) · [denetim.log](denetim.log). İlk yol iki aralıkta kesirli uç farklarını, ikincisi ortak tamsayı paydayla Bernstein katsayılarını denetledi. Kesimde açık kiriş listesiyle kapalı cebirsel hesabı 333396 durumda karşılaştırdık. Denetimde destek katkısı her iki tarafta aynı sabit tutularak kesim farkı sınanıyor. Bunlar geometrik ispatın biçimsel doğrulaması değildir.

> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# İkinci ve üçüncü desteklerin kısa kolları için bir ayrım

15 Aralık 2026 · Doruk Yüksel'in yerel Erdős 982 araştırması · İç denetim D

**(a,c)** [Destek geometrisinin](../paralel44/ISPAT.md) gösterimiyle en küçük çevreleyen diskin merkezini içte taşıyan dar açılı destek üçgeni $XYZ$ olsun. Açıları $X\ge Y\ge Z$ olarak adlandırın. $b_P$ desteğin karşı kenara yüksekliği. $P$'ye yakınlık $|Pq|<b_P$ anlamında, özel köşe ise yalnız bir desteğe yakın köşedir. $PX$ kolu öteki desteği taşımayan sınır yoludur. Bu notta önceden verilmiş belirli bir etiketin en büyük açıyı gördüğünü varsaymıyoruz.

**Sonuç.** $YX$ kolunda $Y$'ye özel her $q$ için $2|Yq|<b_Y$. Ayrıca

1. $\sin^2Y\ge 3/5$ ise aynı $q$'larda $4\cos Y\,|Yq|< b_Y$.
2. $\sin^2Y\le 3/5$ ise $ZX$ kolunda $Z$'ye özel her $q$ için $2|Zq|< b_Z$.

## 1. Kap ve yükseklik hesabı

$P=Y$ ya da $Z$ ve $R$ de üçüncü destek olsun. $|PX|=1$ ölçeğinde $b_P=\sin X$, $b_X=\sin P$. $q=P$ doğrudan sağlıyor. Öteki özel köşede $r=|Pq|$, $s=|Xq|\ge\sin P$ ve $\angle PqX\ge\pi-R$. Kosinüs teoremiyle
$$
             r^2+2r\sin P\cos R\le \cos^2 P.                      \tag{1}
$$

$P=Y$ için $Y>45^\circ$ ve $R=Z\le Y$. (1)'de $\cos R\ge\cos Y$ kullanarak
$$
 r\le\frac{\cos Y}{\sqrt{1+\sin^2Y}+\sin Y}<
       \frac1{\sqrt3+1}<\frac{\sqrt3}{4}\le b_Y/2
$$
çıkar. Bu önceki kısa kol hesabıdır. Şimdi $\sin^2Y\ge3/5$ olsun. Aynı üst sınırdan
$$
 4r\cos Y\le\frac{8/5}{\sqrt{8/5}+\sqrt{3/5}}<4/5<\sqrt3/2\le b_Y.        \tag{2}
$$
Köklerin toplamı 2'yi aşar, çünkü $11+2\sqrt{24}>20$.

$P=Z$ için $R=Y$ ve $\sin^2Y\le3/5$ olsun. $r\ge\sin X/2$ olsaydı (1) gereği
$$
        0\le \frac{4\cos^2 Z}{\sin^2 X}
                  -\frac{4\sin Z\cos Y}{\sin X}-1.                \tag{3}
$$
$t=\cot X$ alın. $X+Y+Z=\pi$ nedeniyle
$$
 \cos Z/\sin X=\sin Y-t\cos Y,\qquad
 \sin Z/\sin X=\cos Y+t\sin Y.
$$
(3)'ün sağı tam olarak
$$
 8\sin^2Y-5-4t\cos Y(3\sin Y-t\cos Y).
$$
İlk iki terimin toplamı en çok $-1/5$. $t>0$ ve $\sin Y-t\cos Y=\cos Z/\sin X>0$ olduğundan son terim kesin negatiftir. Çelişki. Bu ikinci adım aslında $\sin^2Y\le5/8$ için de geçer. $3/5$ seçimi iki hesapta birden sıkı sayısal aralık bırakır. (2)'deki $|YX|$ ölçeği ile (3)'teki $|ZX|$ ölçeği bağımsızdır.

## 2. Geri kol için uygulama

$\sin^2Y\ge3/5$ olsun. $YX$ kolunda $Y$'ye özel bir $q_i$ ve $YZ$ kolunda bir $x\ne Y$ için $|q_i x|\le |q_iY|$ ise
$$
                  |Yx|\le 2\cos(\angle q_iYx)\,|Yq_i|
                              \le 2\cos Y\,|Yq_i|< b_Y/2.
$$
Burada $\angle q_iYx\ge Y$ çevre sırası ile gelir. Demek ki $YZ$ üzerinde $|Yx|\ge b_Y/2$ olanların **hiçbiri** $q_i$'nin geriye bakan eşlerine girmez. $w$ böyle olup $Y$'ye yakın olan $YZ$ hedeflerinin sayısı, $s=h_Y-1$ olsun. Yalnız bu $w$ adet hedefin dışlanması seçimli ilk yarı hesabıyla $W_{q_i}\ge 3i-s+w$ verir. Çünkü $Y$'ye yakın olmayanlar $|q_iY|$'den kesin uzaktır, $i$ geriye hedefin sınıfları en fazla $s-w$ pozitif hedefte biter. $|Yx|<b_Y/2$ olan $YZ$ başlangıç aralığının kendi merkezlerinde ise $W_{x_j}\ge3j-s$. Başka bir destekten de ödeme sayılırsa örtüşen köşe için iki ayrı para yazılamaz. Çifte yakınlık bu son durumda hâlâ mümkündür.

Küçük açı dalında $Y$ ve $Z$ desteklerinin $X$ yönündeki özel aralıkları ayrıdır. Bu aralıklarda $W_{q_i}\ge3i-s$ her biri için kendi indis ve $s$'siyle geçerlidir.

**(b)** Yeni bir adlı dış teorem kullanılmadı. **(d)** Denetim günlüğü. Bu iki destek leması tek başına yeni bir genel yüzde iddiası taşımaz.

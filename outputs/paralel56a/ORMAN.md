> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# En büyük iki kolun ortasına kadar orman, çekirdek için iki zorunlu dış geçiş

15 Aralık 2026 · Tur 56 A · Yazılı ispat adayı

**(a)** En büyük destek açısına özel merkezlerin etkin çekirdek bedeli, iki koldaki **çift yakın** sayılarının kareleri toplamının sekizde birini geçemez. Tek açık koşulla bütün $n$ için %42 üstü sonucu §6'da. **(b)** Yeni bir haricî teorem kullanılmadı. **(c)** Diğer merkezlerin payının yeterince küçük olduğu henüz ispatlanmadı. **(d)** İki ayrı doğrulama §7'de.

## 1. Tanımlar ve sonuç

55. tur §§1–2 ile aynı ortam. Sıkı dışbükey düzlem konumunda $n$ nokta var. $K$ bir köşeden görülen farklı pozitif Öklid uzaklıklarının en büyüğü. En küçük çevreleyen çemberde karşılıklı iki temas varsa yarı sonucu vardır. Diğer halde merkezi içeride tutan bir dar açılı temas üçgeni seçin. Açıları $X\ge Y\ge Z$ olsun. Bir köşesine $P$, diğerlerine $R,S$ diyeceğiz. Harfler açıları da gösteriyor.

$PR$ kolu üçüncü desteği taşımayan sınır yoludur. Bu koldaki her üç etikette ortadaki açı en az $180^\circ-S>90^\circ$, çünkü yol çevreleyen disktedir ve sınır dışbükeydir. Her merkezden iki yöne ayrı ayrı uzaklıklar sıkı artar. $A=|PR|$, $B=|PS|$, $b=A\sin R=B\sin S$, $r_p=|Pp|$. $P$'ye yakınlık $r_p<b$ demektir. Karşı $RS$ yolunun hiçbir etiketi $P$'ye yakın olamaz. Yalnız $P$'ye yakın olana özel diyelim. $D_R$ hem $P$ hem $R$'ye, $D_S$ hem $P$ hem $S$'ye yakın etiket sayısı. Bunlar kol içlerinde ayrı kümelerdir.

Sabit $d>0$ için $G_d$ bütün $d$ uzunluklu kirişlerin çizgesi. Derecesi 0 veya 1 olanlar tükeninceye kadar silinince kalan $2$-çekirdekteki dereceler $h'_{p,d}$, silinenlerde sıfır. $PR$'nin içindeki bir $p$ için $d\le\min(r_p,|Rp|)$ ve tam $PR$ dışından en az bir $z$ ile $|pz|=d$ olsun. Bunlar etkin kayıtlar. $PS$ için aynı. 55. turdaki tablo (1) ile bir kaydın bedeli $(w(h,a)-2(h-h'))_+$ olup $h'$ en az 3 olmalıdır. Özellikle bedel en fazla $2(h'-2)_+$. $B_P$ yalnız $P$'ye özel merkezlerdeki etkin kayıtların toplam bedeli olsun.

**Teorem.**
$$
\begin{aligned}
 P\ge60^\circ &\implies B_P\le (D_R^2+D_S^2)/2,\\
 P=X &\implies B_P\le (D_R^2+D_S^2)/8.
\end{aligned}                                                    \tag{1}
$$
$P=Y\ge60^\circ$ ve yalnız $YX$ kolundaki $P$-özel merkezler alınıyorsa ikinci sınır da geçerlidir. Kesimde karşılaşılan her uzunlukta her iç çekirdek bileşeni için sağdan ayrıca 4 çıkarılabilir. Burada yalnız soldaki bedeli pozitif olan uzunlukları kullanmak yeterlidir. §4 bu düzeltmenin tam tanımını verir.

## 2. Orman leması

**(a)** $P=X$ iken $P$ ile birlikte $PR$ kolunda $r_y\le |Ry|$ ve $PS$ kolunda $r_p\le |Sp|$ sağlayan bütün etiketler alınsın. Her $d$ için $G_d$'nin bu kümede oluşturduğu altçizge ormandır. Başka etiketler silinse de sonuç korunur.

Karşılıklı kollarda $y\in PR,p\in PS$ olsun. $P$ başlangıç, $PR$ yönü yatay sağ, $PS$ yönü $P$ açısında olsun. $Py$ yönü $-\delta$, $Pp$ yönü $P+\beta$. $\psi=\angle yRP$, $\nu=\angle pSP$ yazın. $\psi\le\delta$, $\psi+\delta\le S$ ve $\nu\le\beta$, $\nu+\beta\le R$ olduğundan $\psi+\nu\le P$. Daha sonraki $y',p'$ için $yy'$ yönüne $\gamma$, $pp'$ yönüne $P-\eta$ dersek dışbükeylikten
$$
 -\delta<\gamma\le\psi,\qquad -\beta<\eta\le\nu,\qquad \gamma+\eta\le P .
$$

Olası bir çevrimin en dış etiketinin yarıçapı $r_y\ge d$ olsun. Aynı kolda ondan önce en fazla bir komşusu olabilir, $P$ de bu sayıya dahildir. En dış yarıçap yüzünden kendi kolunda ileride komşu yoktur. Öbür kolda bir $p$ komşusu bulunur. [İki uç leması §1](../paralel55a/IKIUC.md) uyarınca $d\le\min(r_y,|Ry|)$ ve $P\ge60^\circ$ iken $p$'nin $PR$ üzerinde tek $d$ komşusu $y$'dir ve $r_p<d$. Dolayısıyla $p$'nin çevrimdeki ikinci komşusu ancak kendi kolunda daha sonraki $p'$ olabilir. $P,y,p',p$ dörtgeninde köşegenlerin büyük toplamı $r_{p'}+d>r_y+d$ verir. Çelişki. Kollar değişirse aynı hesap.

Bütün yarıçaplar $d$'den küçükse çevrimde $P$ yoktur ve her kiriş karşılıklı kollar arasındadır. Çevrimde $r_y+r_p$ en küçük kenar $yp$ olsun. Komşu iki kenar $yp'$ ve $py'$ ise $p',y'$ kendi kollarında daha ileridedir. $|yp|=|py'|=|yp'|$ eşitlikleri, kareleri açınca
$$
 r_p\cos(P+\beta-\gamma)> r_y\cos(\delta+\gamma),\qquad
 r_y\cos(P+\delta-\eta)> r_p\cos(\beta+\eta)
$$
verir. Sıkı farklar $|yy'|/2$ ve $|pp'|/2$. Dört açı da $(0,180^\circ)$ içindedir. Nitekim $P+\beta+\delta<180^\circ$ ve $P\ge\gamma+\eta$. Aynı nedenle $P+\beta-\gamma\ge\beta+\eta$ ve $P+\delta-\eta\ge\delta+\gamma$. Eşitsizliklerin toplamı imkânsızdır. Bu, lemayı ispatlar.

**Toplam uzaklık sonucu.** Böyle bir $U$ içinde $u$ etiket varsa
$$
 \sum_{p\in U}D_p(U)=\binom u2+\sum_d c_d(U),
$$
burada $c_d(U)$ izole köşeler hariç bağlı bileşen sayısıdır. Her ağaçta köşe sayısı kenar sayısından bir fazladır. $P\in U$ ise $\sum_d c_d(U)\ge D_P(U)\ge(u-1)/2$. [Önceki özel uç hesabı](../paralel45_sira/ISPAT.md) bu alt sınırı özel etiketler için veriyordu.

**Kesim sürümü.** $P\ge60^\circ$ ve $d\le b/3$ iken $s<b-d$ için $r_p\le s$ etiketlerinin oluşturduğu $G_d$ yine ormandır. İlk çevrim halinde $|Ry|\ge A-s>d$ yeterli olduğu için aynı ispat yürür. İkinci halde $r_y,r_p<d\le b/3$. $P$'den $yR$ doğrusuna uzaklık $A\sin\psi\le r_y$ ve $P$'den $pS$ doğrusuna uzaklık $B\sin\nu\le r_p$. Böylece $\psi,\nu<30^\circ$ ve $\gamma+\eta<P$. En büyük açı varsayımı bu sürümde gerekmiyor.

## 3. Etkinlik iki kolun özel bölgesini birden kısaltır

**(a)** $P\ge60^\circ$. $PR$ üzerinde özel bir $p$ için $u=r_p/A$ yazın. $|Rp|/A\ge\sin P$ ve $\angle PpR\ge180^\circ-S$ olduğundan
$$
 u^2+2u\sin P\cos S\le \cos^2 P.
$$
Özellikle $u<\cos P$. Önce etkin kayıttaki $z$'nin karşı $RS$ kolunda olamayacağını gösterelim.

* $R\ge45^\circ$ ise $S\le75^\circ$. $u\ge \sin R/2$ varsayımı sol tarafı en az $1/8+\sin45^\circ\sin60^\circ\cos75^\circ>1/4$ yapar. Oysa $\cos^2P\le1/4$. Demek $2r_p<b$, dolayısıyla $r_z\le2r_p<b$.
* $R<45^\circ$ iken $\delta=\angle pPR\ge R$ ise $p$'den $RS$ doğrusuna uzaklık $b-r_p\sin(R-\delta)\ge b>r_p$. $RS$ yolu doğrunun $P$ karşısındaki kapalı tarafındadır. Eğer $\delta<R$ ise $u^2-2u\cos\delta+\cos^2P\ge0$, çünkü $|Rp|\ge A\sin P$. $u<\cos P<\cos\delta$ olduğundan
$$
 u\le \frac{\cos^2P}{\cos\delta+\sqrt{\cos^2\delta-\cos^2P}}
 <\cos^2P\le \cos P/2< \sin R/2 .
$$
Payda $1/\sqrt2+1/2$'den büyüktür. Yine $r_z<b$.

Şimdi $z$ zorunlu olarak $PS$ kolu içindedir. $\beta=\angle zPS$. $d\le r_p$ ve kosinüs teoremi $P+\delta+\beta<90^\circ$ verir. Dolayısıyla $\cos\delta>\sin P$. Yukarıdaki $u^2-2u\cos\delta+\cos^2P\ge0$ ifadesini kullanınca
$$
 u<\mu=\frac{\cos^2P}{\sin P+\sqrt{2\sin^2P-1}}
       =\sin P-\sqrt{2\sin^2P-1}.                                \tag{2}
$$

$q_R=\mu/\sin R$, $q_S=\mu/\sin S$, $q=\max(q_R,q_S)$ yazın. Bu tek kaydın varlığı **iki koldaki bütün özel etiketler** için
$$
                         r_y<qb                                             \tag{3}
$$
sonucunu verir. $PR$'de $p$ ve öncesi yarıçap monotonluğuyla, $p$ sonrası $\angle yPR<\delta$ sayesinde (2) ile çıkar. $PS$'de $z$ ve öncesi için [sıra leması](../paralel55a/IKIUC.md) $r_z<d\le r_p$ verir. Sonrası için $\angle yPS<\beta<90^\circ-P$ ile (2) uygulanır.

Ayrıca $\sin R,\sin S>\cos P$. Böylece
$$
                    q<\sqrt3-\sqrt2<1/3.                                  \tag{4}
$$
Çünkü $\mu/\cos P=\cos P/(\sin P+\sqrt{2\sin^2P-1})$ ifadesi $P\ge60^\circ$ aralığında azalır.

## 4. Çekirdek dışarıya kaç kiriş yollar?

**(a)** Bedeli pozitif olan seçili kayıtların uzunluk kümesine $\mathcal L$ diyelim. Boşsa sonuç doğrudan. $d\in\mathcal L$ için $d\le d_0\le qb$ olacak şekilde $d_0$ seçin. $d_0/\sin P\le s<b-d_0$ kesiminde $r_y\le s$ olan **tam çizgenin 2-çekirdeğinde kalmış** köşelerin kümesi $U_d(s)$ olsun. Bu köşeleri önce seçip sonra çekirdek almıyoruz. İçerideki çekirdek altçizgesinin izoleler dahil bileşen sayısı $k_d(s)$. Her seçili etkin kayıt bu kümededir, çünkü dış kiriş $d\ge r_p\sin P$ sağlar. İçerisi §2 ile ormandır. Çekirdekten çıkan kirişlerin tam sayısı
$$
 C_d(s)=\sum_{y\in U_d(s)}(h'_{y,d}-2)+2k_d(s).                  \tag{5}
$$
Bu, derece toplamından $2(|U_d(s)|-k_d(s))$ çıkarmaktır. Özellikle $k_d(s)\ge1$.

Çıkışın dış ucu $r>s$ ve $r<b$ sağlar. Bir koldaki dış uçtan $P$'ye veya öteki kola uzunluk en az $r\sin P>d$ olur. Yani her çıkış **aynı kolda** kalır. Kesim $d_0/\sin P$'den $b-d_0$'a ilerlerken yeni içeri giren her çekirdek köşesi de böyle bir koldadır. Bütün komşuları $P$-yakındır ve kendi kolundadır. Bu yüzden bir önceye ve bir sonraya tam birer komşusu vardır. Sonuçta $C_d(s)$ her kolda ayrı ayrı sabittir. Aynı işlem içeri tek komşuyla bağlanan bir yaprak ekler, dolayısıyla $k_d(s)$ de sabittir, $k_d$ yazalım.

İki kolda $d\in\mathcal L$ üzerinden toplanmış çıkış sayıları $C_R,C_S$, seçilmiş toplam bedel $W$ olsun. (5) ve her bedelin $2(h'-2)$'yi geçmemesiyle
$$
                        W+4\sum_{d\in\mathcal L} k_d\le 2(C_R+C_S).         \tag{6}
$$

## 5. Yalnız çift yakınları kullanarak kesmek

**(a)** $j=R,S$ kolunda bir çıkışın iki ucu sırasıyla $(s-d_0,s]$ ve $(s,s+d_0]$ yarıçap aralıklarındadır. Aynı kesimde kirişler tekrarsızdır, çünkü bir çiftin uzunluğu tektir. $s_1=qb+d_0$ seçilirse $s_1\ge d_0/\sin P$ ve $s_1+d_0<b$ olur. İki aralığın etiketleri (3) ile hem $P$'ye hem de öteki uç desteğe yakındır. Bir kolda bu iki aralıkta $x_1,x_2$ etiket varsa
$$
             C_j\le x_1x_2,\qquad 2\sqrt{C_j}\le x_1+x_2\le D_j.
$$
Böylece (6) ilk iddiayı verir.

Eğer $qb+4d_0<b$ ise $s_3=qb+3d_0$ ikinci bir kesimdir. Orada iki yeni aralıkta $x_3,x_4$ etiket olsun. Çıkış sayısı değişmediği için
$$
      4\sqrt{C_j}\le x_1+x_2+x_3+x_4\le D_j.                         \tag{7}
$$
Dört aralık ayrık ve yalnız çift yakınlardan oluşur. Dolayısıyla $W+4\sum k_d\le (D_R^2+D_S^2)/8$.

* $P=X$ ise $R,S\ge180^\circ-2P$. Bu yüzden $q\le\mu/\sin(2P)\le1-\sqrt{2/3}<1/5$. İkinci eşitsizlik $\mu/\sin(2P)=\cos P/(2\sin P(\sin P+\sqrt{2\sin^2P-1}))$ ile görülür. $d_0=qb$ yeterlidir.
* $P=Y\ge60^\circ$, $R=X$, $S=Z$ ise yalnız $PR$'deki özel kayıtlar için $d_0=q_R b$ alın. $q=q_S$. $t\mapsto\csc t$ fonksiyonu $(0,180^\circ)$ aralığında dışbükeydir. Türevler radyanla alınırsa ikinci türev $\csc t(1+2\cot^2t)>0$. $Y\le X\le90^\circ$ aralığında
$$
 q_S+4q_R=\mu(\csc(X+Y)+4\csc X)
 \le\max\{\mu(\csc(2Y)+4\csc Y),\;\mu(\sec Y+4)\}<1 .
$$
İlk uçta $\sin Y\ge\sin(2Y)$ ile $5(1-\sqrt{2/3})$ üst sınırı vardır. İkincisinde $\mu\sec Y\le\sqrt3-\sqrt2$, $4\mu\le2(\sqrt3-\sqrt2)$ kullanılır.

## 6. %42 için kalan zorunluluk

**(a,c)** 55. tur teoremi (2) ile $P=X$, $B_{\rm kalan}=B_*-B_X$, $\ell(n)=179n/18000-763/3600$, $c=34043/81000$ alın. O zaman
$$
 K\ge\left\lceil cn-\frac12-
 \frac{\big(B_{\rm kalan}+(D_Y^2+D_Z^2)/8-4\sum k_d-\ell(n)\big)_+}{10n}
 \right\rceil .                                                  \tag{8}
$$
$\mathcal L$ burada pozitif $B_X$ bedeli veren bütün uzunluklar. Özellikle
$$
             B_{\rm kalan}+(D_Y^2+D_Z^2)/8\le9n^2/3200
 \quad\Longrightarrow\quad
 K\ge\left\lceil\left(\frac{21}{50}+\frac{7}{2592000}\right)n-\frac12\right\rceil .
$$
$n\ge25$ için $\ell(n)>0$ ve $c-9/32000=21/50+7/2592000$. Küçük $4\le n\le24$ için $K\ge2n/5$ yeter, $n=3$ doğrudan. Örneğin $B_{\rm kalan}=0$ ve $D_Y+D_Z\le3n/20$ yeterli. Daha genel olarak $D_Y+D_Z=o(n)$ ise $X$-özel bedelin kendisi $o(n^2)$ olur.

**(c)** Geçişi zorlayan teorem başka tür merkezlerin bedelini tek başına sınırlamıyor. Önceki 36 nokta genel $B_*>0$ tanığı olarak kalıyor. Çekirdeğin tamamını silmek veya her iki koldaki her noktaya özelliği taşımak için gerekçe yok. Genel %42 ve %50 bu nottan çıkmıyor.

## 7. Bağımsız denetimler

**(d)** Sürücü · Homojen hesap · Gram hesabı · Koordinatlar · Çıktı. Python 3 ve ilk yöntem için SymPy kullanılır.

~~~sh
python3 -B outputs/paralel56a/tekrar.py
~~~

İlk yöntem $i<j<k$ determinantlarını ve bütün kare uzaklıkları doğrudan hesaplıyor. Her renk için yaprak silme ile çevrimsizliği ve asıl çokgendeki çekirdeği kontrol ediyor. İkinci yöntem ortak tam ölçeğe geçip çevre kenarlarının tek tarafını ve Gram tablosunu kullanıyor. Her renkte kiriş eklendikçe iki uç aynı bileşende mi diye kontrol ediyor. Çekirdeği ise geri dönmeden devam edilemeyen yönlü kirişleri çıkararak saptıyor. Sabitler birinci yöntemde köklü ifadelerle, ikincide tamsayıya indirgenmiş karelerle karşılaştırıldı.

* Düzgün 24-gende çevrel yarıçap 1, destekler $0,8,16$ ve $P=0$. Birinci yöntemde 4 ile ölçekli koordinatlar $1,\sqrt2,\sqrt3,\sqrt6$ bazında. İkincide çevre adım farkları kullanıldı. §2'nin ortalara kadar altkümesinde $(u,\sum D_p(U),\sum c_d(U))=(9,56,20)$. Küçük kirişin tam çizgesi çevrimdir. $d_0=27/100$ ile $s=2d_0,4d_0$ kesimlerinde içte sırasıyla 5 ve 9 etiket, tek bağlı yol var. Birinci çıkış çiftleri $(2,3),(21,22)$, ikinciler $(4,5),(19,20)$. Uçların tümü çift yakın. Bu kesimler (5) için doğrudan sınamadır, burada etkin dal varsayılmıyor.
* 36 nokta örneğinin 2 anahtarı ve 75 nokta örneğinin 5 anahtarı ortak $[a,b,c,d,e]\mapsto((a+b\sqrt3)/e,(c+d\sqrt3)/e)$ gösterimine alındı. 36 noktada $K=35$, $B_*=4$, en büyük destek 24. Burada $D_R=D_S=0$ ve $B_X=0$. §2 altkümesinde $(13,152,74)$ çıktı. Demek bu gerçek örnekteki giderin bütünü başka merkezlerde.
* 75 noktada $K=74$, $B_*=0$. En büyük destek 0 seçilirse §2 altkümesinde $(32,967,471)$ ve en büyük tek renk derecesi 3 bulunuyor. Orman içinde bile 3 derece mümkün. 25 seçilirse $(20,380,190)$ çıkıyor. İki seçimde özel etkin kayıt sayıları sırasıyla 79 ve 59. Bunlar pozitif çekirdek bedeli veren kayıtlar değil.

Sonlu denetimlerin işi örneklerdeki sayıları, kesimleri ve cebirsel karşılaştırmaları sınamaktır. Genel geometrik adımlar yazılı ispata dayanıyor. Lean 4 veya bağımsız hakem doğrulaması henüz yok.

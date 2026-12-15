> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# Komşu uzaklık sıralarıyla iki yönde sayım

14 Aralık 2026 · Doruk Yüksel · Yapay zekâ destekli yerel araştırma

**(a) Teorem adayı.** Sıkı dışbükey düzlem çokgeninin $n\ge3$ köşesi için $D_p$ bir köşeden diğer köşelere görülen farklı pozitif Öklid uzaklıklarının sayısı olsun.
$$
 \boxed{K=\max_p D_p\ \ge\ \left\lceil\frac{127}{315}n-\frac12\right\rceil.}           \tag{1}
$$
Baş katsayı yaklaşık **%40,31746**. **(c)** Koşulsuz bir yazılı kanıttır, tamamı henüz Lean'de veya dış hakemlerce doğrulanmadı. İlk yarı kesit leması bu kanıtın parçası. Eski altı merkezli cebirsel engel ve büyük boyut taslağı kullanılmıyor. İlk yöndeki sayımı yayılım hesabı geliştirdi. Burada en büyük destek açısına komşu iki yayda geriye doğru da sayıyoruz. Bu üçgeni biz seçiyoruz. Etiketlenmiş bir çokgenin belirli bir köşesinin en büyük açıya sahip olduğunu varsaymıyoruz.

## 1. İlk yarı ve pozitif katkı

$T=\sum_p D_p$, $m=\lfloor n/2\rfloor$. Her satırda **önce sıfırdaki merkezin kendisi** var. $A_p(k)$ ilk $k$ sırada tamamen biten uzaklık sınıfı sayısıdır, sıfır sınıfı buna dahildir. $S_p$ yalnız pozitif tekil sınıfları ve $H_p$ her $h\ge4$ boylu sınıftan $g(h)=\binom{h-2}2$ katkılarını saysın. $g(1)=g(2)=g(3)=0$. Toplamları $S,H$.

Kesit lemasının (1)'i ve girişindeki özdeşlikler ile
$$
\begin{aligned}
 W_p&=3A_p(m)-m+H_p+2S_p, \qquad W=\sum_p W_p,\\
 W &\le Q+2H+2S+n=10T-4n^2+5n-Q\le 10T-4n^2+4n.                 \tag{2}
\end{aligned}
$$
Her $W_p\ge0$. Çünkü ilk $m$ yerdeki tam sınıfların $3-h+g(h)$ katkıları negatif değildir, sıfır sınıfı 2 verir. Yarım kalan sınıfın kullanılan $r<h$ yeri için $g(h)-r\ge-2$.

$1\le k<n$ için iki kısıt daha kullanacağız.
$$
 W_p\ge3A_p(k)-k-2-\tfrac12(k-m)_+,\qquad
 H_p\ge n-k-3(D_p+1-A_p(k)).                                 \tag{3}
$$
İlkinde $k\le m$ ise $k$ sonrasında ve $m$'den önce tamamlanan her sınıf, bu aralıktaki $r$ üyesi için $3-r+g(h)\ge0$ getirir. Son eksik sınıf en çok 2 kaybettirir. $k>m$ için
$$2(A_p(k)-A_p(m))\le k-m+S_p+1.$$
Çünkü $(m,k]$ aralığında biten sınıflardan tekiller ve solda kesilmiş olabilecek bir sınıf dışındakiler en az ikişer yer gerektirir. Bunu $3/2$ ile çarpmak yeterlidir. (3)'ün ikinci kısmında ilk $k$'dan sonraki tüm etiketler henüz bitmeyen sınıflardadır. Her sınıf $h\le3+g(h)$ etiket alır.

## 2. Üç temas ve yakınlık

$c=127/315$, $d=6c-2=44/105$. $n\le94$ için $K\ge(2n-1)/5$ sonucu (1)'i verir. $n\ge95$ ve $K<cn-1/2$ varsayalım.

En küçük çevreleyen diskin merkezi temasların dışbükey zarfındadır. Aksi halde bu zarfa doğru yeterince küçük bir kaydırma en büyük uzaklığı küçültür. Temaslardan iki tanesi bir çap oluşturursa, aralarındaki iki yaydan birinde en az $n/2$ kenar vardır. Çapın ucundan bu yay boyunca uzaklıklar sıkı artar, sonuç çıkar. Çap yoksa temas çokgenini üçgenleyin. Merkez bir köşegende olamayacağından onu içte taşıyan bir destek üçgeni vardır. Açıları dardır. Destekler $X,Y,Z$ olsun, en büyük açıyı $X$ olarak adlandırın. Büyük harfler gerektiğinde açılarını da gösterir.

$XY$ yayı $Z$'yi taşımayan sınır yoludur. Yay üzerindeki her ara $w$ için $\angle XwY\ge\pi-Z$. Çünkü $w$ çevreleyen disk içinde ve $XY$ doğrusunun $Z$ karşısındaki yanındadır. Herhangi üç yay köşesi $a,b,e$ sırasında $\angle abe\ge \angle XbY\ge90^\circ$. Aynı özellik çap durumunda zayıf dik açıyla geçerlidir. Böylece yayda bir pinden aynı yöne doğru uzaklıklar sıkı artar. Her yayın kenar sayısı en çok $K$ ve bu yüzden en az $n-2K>n/6+1$'dir.

Herhangi bir destek $P$ için karşı kenara yüksekliği $b_P$, $|Pq|<b_P$ olan köşe sayısını $h_P$ yazın. $P$ kendisi sayılır. Karşı yaydaki hiçbir hedef yakın olamaz. Diğer iki yayda yakın etiketler baştan birer aralık oluşturur. Her yakın sınıfta en fazla iki üye bulunur. Her ara etiket en az bir desteğe yakındır. Nitekim
$$
 |Xw|^2+|Yw|^2\le |XY|^2 < |XY|^2(1+\cos Z\cos(X-Y))=b_X^2+b_Y^2.
$$
Bir desteğin kendisi yalnız kendisine yakındır. Dolayısıyla $L=h_X+h_Y+h_Z-n\ge0$ tam iki desteğe yakın etiketlerin sayısıdır. $s_P=\min(m,h_P)$ diyelim. Her $h_P\le2K+1<2cn$.

## 3. Her destekte ileri yöndeki katkı

Bir $P$ sabitken $h=h_P$, $s=s_P$. $1\le k\le h$ için ilk $k$ sıradaki $k-1$ hedefin $t_1(k),t_2(k)$ tanesi sırasıyla iki kol üzerindedir. Eşitlikte dilediğimiz üyeyi seçeriz. Her bir kolda baştan $t$ etiket alınır. O kolda $P$'den $i$ kenar sonra gelen $q_i$ için
$$
 A_{q_i}(k)\ge1+(t-i)_+.                                    \tag{4}
$$
Gerçekten seçilen ve $q_i$ sonrasında bulunan her $y$ için, seçilmeyen her $z$ etiketiyle çevre sırası $P,q_i,y,z$'dir (gerekirse yönü ters okuyun). Kesişen köşegenlerle $|Py|+|q_i z|>|Pz|+|q_i y|$ ve $|Py|\le |Pz|$. Bu yüzden $|q_i y|<|q_i z|$. $y$'nin tüm sınıfı ilk $k$ yer içinde biter. $q_i$'den sonra aynı koldaki bu hedeflere uzaklıklar farklıdır. Sıfır da bir sınıftır.

İki kolda aynı $i$ konumlarını eşleyin, $1\le i\le j=\lfloor s/6\rfloor$. Bir etiket $P$'ye yakın değilse o etiketten bu adımda **sıfır** alın. Yakınsa $W_{q_i}$ alın. Bu toplamı $U_i$ yazın. (3) ve (4)'ten
$$
 U_i\ge s-1-6i.                                             \tag{5}
$$
Tek koldaki alt sınır $3(t-i)+1-s$'dir ve $i>t$ olunca negatiftir. İki kolda $t_1(s)+t_2(s)=s-1$ kullanılır.

$h\ge m$ ise doğrudan $W$ tanımı ve (4), $k=m$ için $U_i\ge s+3-6i$ **artı** yakın oldukları için sayılan konumların $H$ katkılarını verir. Yakın olmayan bir konumun bu destekteki $W$ ve $H$ katkısını birlikte sıfır alırız. $k=h$ ile (3) ve (4)'ün ikinci kullanımı, bu ekin en az $(h-dn-6i)_+$ olduğunu gösterir. Gerçekten tek kolda $H_{q_i}\ge n-h-3K+3(t(h)-i)$. Yakın olmayan yerde sağ taraf negatiftir, çünkü $i>t(h)$ ve $3K\ge n$ (kısa kanıt). İki tarafı toplarsak $2n+h-3-6K-6i>h-dn-6i$.

Aynı yayda karşı uçlardan seçilen konumlar ayrıktır, çünkü $2\lfloor m/6\rfloor\le n/6$. Desteğin kendi $W_P$ değeri en az $s/2-2$'dir, (3)'te $A_P(s)\ge s/2$. Böylece her destekte, kendi katkısı dahil
$$
 W_P+\sum_{i=1}^j U_i\ge
 \frac{s^2+\mathbf1_{h\ge m}(h-dn)_+^2}{12}-\frac{s}{6}-5.    \tag{6}
$$
Ayrıntı olarak, $\sum_{i=1}^j(s+3-6i)=j(s-3j)\ge s^2/12-3$. (5)'te ayrıca $4j\le2s/3$ çıkar. $h\ge m$ durumunda $4j$ çıkarılmaz ve $u=(h-dn)_+\le (2c-d)n<m=s$ için
$$\sum_{i=1}^j(u-6i)_+\ge u^2/12-u/2.$$
Son eşitsizlik $r=\lfloor u/6\rfloor$ ile farkın $(u-6r)(6-u+6r)/12\ge0$ olmasından gelir. $u/2\le s/2$ yeterlidir.

## 4. En büyük açıdaki geri yön

**Yeni geometrik adım.** Yalnız $X$'e yakın bir $q\ne X$ için
$$
                           |Xq|< b_X/3.                       \tag{7}
$$
$q\in XY$ olsun, $XZ$ durumu aynı. $|XY|=1$ ölçeğinde $u=|Xq|$ ve $v=|Yq|\ge\sin X$. Kap açısı ve kosinüs teoremi ile
$$
 u^2+v^2+2uv\cos Z\le1,\qquad
 u<\frac{\cos^2 X}{2\sin X\cos Z}\le\frac{\cos X}{2\sin X}.
$$
$\pi/2<X+Z\le2X<\pi$ olduğu için $b_X=\sin Y=\sin(X+Z)\ge2\sin X\cos X$. $X\ge\pi/3$ ile $u<b_X/(4\sin^2 X)\le b_X/3$.

Yine $h=h_X$, $s=s_X$ alın. Her kolda $X$'ten başlayan yalnız $X$'e yakın aralığın uzunluğunu, $X$ hariç, sırasıyla $v_1,v_2$ yazın. Bunların baştan birer aralık olması, $X$'e uzaklığın artması ve diğer desteğe uzaklığın azalmasından gelir. $v_1+v_2\ge h-1-L$.

Böyle bir aralıkta $i$'inci $q_i$ için aynı yaydaki **geriye doğru** $i$ hedef (sonuncusu $X$) farklı uzaklıklardadır. Bu uzaklıklar en çok $|Xq_i|$. $X$'e yakın olmayan her $z$ için $|q_i z|\ge b_X-|Xq_i|>|Xq_i|$. Dolayısıyla $A_{q_i}(h)\ge i+1$. (3) ile
$$
 W_{q_i}\ge(3i-a)_+,\qquad a=h+(h-m)_+/2-1 .
$$
$i\le\lfloor s/6\rfloor$ iken sağ taraf sıfırdır. İki başka desteğe yakın olmayan bu etiketlerden §3'te o destekler için pay alınmadı. O halde aşağıdaki toplam (6)'ya eklenebilir.
$$
\begin{aligned}
\sum_{l=1}^2\sum_{i=1}^{v_l}(3i-a)_+
 &\ge\sum_{l=1}^2\frac{(3v_l-a)_+^2}{6}
 \ge\frac{(3(v_1+v_2)-2a)_+^2}{12}\\
 &\ge\frac{(s-1-3L)_+^2}{12}\ge\frac{(s-3L)_+^2}{12}-s/6 .
\end{aligned}
$$
İlk adım artan fonksiyonun sağ uç toplamı, ikincisi iki kare eşitsizliğidir.

## 5. Son katsayı

$z_P=\min(h_P,n/2)$ ile
$$
 J=\sum_P\left(z_P^2+\mathbf1_{h_P\ge m}(h_P-dn)_+^2\right)+(z_X-3L)_+^2 .
$$
$s_P$ ile $z_P$ farkı en çok $1/2$, dolayısıyla dört karedeki toplam kayıp en çok $2n$. (6) ve §4 toplamında $\sum s_P+s_X\le2n$ ile
$$ W\ge J/12-n/2-15.                                         \tag{8}$$

**İddia.** $J\ge8n^2/21$. $h_P\ge n/2$ olanlara doymuş diyelim. $m\le h_P<n/2$ varsa fazladan pozitif karesini kullanmaya gerek yoktur. Aşağıda yazılan doğrusal birleşimlerde negatif terimlerin yerine pozitif kısımlarını almak yalnızca üst sınırı büyütür.

* Hiç doymuş yoksa $n=2h_X/3+h_Y+h_Z+(h_X-3L)/3$. Cauchy–Schwarz ile $J\ge9n^2/23$.
* Yalnız $X$ doymuşsa $(7/6-d)n=(h_X-dn)+h_Y+h_Z+(n/2-3L)/3$. Dolayısıyla $J\ge n^2(1/4+9(7/6-d)^2/28)$.
* Yalnız $Y$ veya $Z$ doymuşsa, örneğin $Y$, $(1-d)n=(h_Y-dn)+2h_X/3+h_Z+(h_X-3L)/3$. Buradan $J\ge n^2(1/4+9(1-d)^2/23)$.
* En az iki doymuş destekte $J\ge n^2/2$.

Dört kesir de $8/21$'i geçer. (8) ve $n\ge95$ ile $W\ge(2/63)n^2-n$. Bunu (2)'ye koyunca $10T\ge(4+2/63)n^2-5n$ ve $K\ge T/n\ge(127/315)n-1/2$ çıkar. Başlangıçtaki varsayımla çelişki. $\square$

**Kapsam.** $K$ hakkındaki varsayım, kaplardaki konumların ayrıklığında ve (6)'da kullanılıyor. Bu nedenle (1) bir köşe sonucudur. Her çokgende ortalama için (1)'i ileri sürmüyoruz.

## 6. Denetim

**(d)** Sıra hareketi · yakın konumlar ve ödemeler · iki yönde yeniden inceleme · ayrı kare eniyilemesi · toplu kayıt.

Numbers44.lean içindeki `fourCases` dört kare durumunu, `arithmetic` ve `shortRange` son aritmetiği, `oneThird` ise (7)'deki trigonometrik girdilerden sonraki cebiri doğrular. Diğer önermeler de derleme kaydında listeleniyor. `arithmetic` üst ve alt sınırları hipotez olarak alır. **Çokgenin bu hipotezleri sağladığının tüm ispatı Lean'e geçirilmedi.** Bu bölümdeki sayısal denetimler de geometrik ispatın yerine geçmiyor.


## 7. Sabit kayıp içermeyen biçim

**(a)** $n\ge17$ için ayrıca
$$\boxed{K\ge \left\lceil 441n/1100\right\rceil.}$$
En büyük üç çapraz hesabı bu boyutlarda $5K>2n$ verir. Dolayısıyla $5K\ge2n+1$. $n\le220$ için $2n/5+1/5\ge441n/1100$. $n\ge221$ için $127n/315-1/2\ge441n/1100$, çünkü $157n\ge34650$. Bu son iki öncülden tamsayı çıkarımı uniformBound içindedir. Doğrudan katsayı yaklaşık %40,09091. Daha büyük $n$ için (1)'i korumak yararlı.

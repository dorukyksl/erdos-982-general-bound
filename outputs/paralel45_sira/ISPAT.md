> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# İki kolda eşuzaklık kaybının karşı sırada geri alınması

14 Aralık 2026 · Doruk Yüksel · Yerel araştırma notu, yapay zekâ desteğiyle

**(a) Teorem adayı.** Sıkı dışbükey düzlem çokgeninin en küçük çevreleyen diskinde, merkezi içte taşıyan üç temas köşesi $X,Y,Z$ olsun. Böyle bir üçgen dar açılıdır. En büyük açıyı $X$ olarak adlandırın. Yüksekliği $b_P$ olan bir destekte $|Pq|<b_P$ koşuluna yakınlık diyelim. Yalnız $X$'e yakın köşeler kümesi $V$ olsun. Destek $X$ de $V$ içindedir. $v=|V|$, $D_p(V)$ köşe $p$'den $V$'deki diğer etiketlere gidilen farklı pozitif Öklid uzaklıklarının sayısı.

$$
 \boxed{\sum_{p\in V}D_p(V)\ge\binom v2+D_X(V)\ge (v^2-1)/2.}                       \tag{1}
$$

İki kolun her birinden keyfî sayıda etiket atılırsa, $X$ tutulduğu sürece (1) geriye kalan altkümede de geçerlidir. Burada en küçük disk ve destek üçgeni **başlangıç çokgeninde** sabittir. Dış taraftaki $b=n-h_X$ hedefe bakarak da, $h_X$ bütün $X$-yakın etiketlerin sayısı olmak üzere,

$$
 \boxed{K\ge \frac v2-\frac1{2v}+b-\frac{b(b-1)}{2v}.}            \tag{2}
$$

Özellikle $v=h_X\ge n/2$ ise $K\ge\lfloor n/2\rfloor$. Bu yeter koşulda önceki iki monoton kol hesabının $v\ge 2n/3$ eşiği bu özel geometride $v\ge n/2$'ye iner. **(c)** Koşul her çokgende sağlanmaz, genel yarı problemi açık. Tam Lean ve dış hakem doğrulaması yoktur.

## 1. Açısal ve sayısal kısıtlar

$XY$ ile $Z$'yi taşımayan sınır yolunu belirtelim. Bu yaydaki bir $q$ ara köşesi için $\angle XqY\ge\pi-Z$. Gerçekten $q$ çevreleyen disktedir ve $XY$ doğrusunun $Z$ karşısındaki tarafındadır. Aynı açı karşılaştırması $X,q,Y$ yerine o sırada üç yay köşesi alınırsa dik açı alt sınırını korur. Bu nedenle yayda bir merkezden aynı yönde ilerleyen hedeflere uzaklıklar sıkı artar. Karşı $YZ$ yayının hedefleri $X$'e yakın olamaz. $V$'nin iki kolu $XY$ ve $XZ$ üzerinde $X$'ten başlayıp dışa doğru sıralıdır.

$r_q=|Xq|$ olsun. $q\in V\setminus\{X\}$ için [önceki yükseklik hesabını](../paralel44/ISPAT.md) keskinleştirerek
$$
 r_q< b_X/3,\qquad r_q< |XY|/4\quad(q\text{, }XY\text{ kolunda})   \tag{3}
$$
buluyoruz. İkinci ifade $XZ$ kolunda $|XZ|/4$ olur. Gerçekten $|XY|=1$ ölçeğinde $u=r_q$, $w=|Yq|\ge\sin X$ ve $\cos Z\ge\cos X>0$. Kosinüs teoremiyle
$$
 u^2+2u\sin X\cos X\le \cos^2 X.
$$
Buradan
$$
 u\le \frac{\cos X}{\sqrt{1+\sin^2 X}+\sin X}
 \le \frac1{\sqrt7+\sqrt3}<\frac14.
$$
Öte yandan $u<\cos X/(2\sin X)$ ve $b_X=\sin(X+Z)\ge\sin(2X)$, çünkü $\pi/2<X+Z\le2X<\pi$. $4\sin^2 X\ge3$ ile ilk iddia çıkar.

$XY$ yönünü sıfır, $XZ$ yönünü $X$ açısı yapın. $XY$ kolundaki $y$ için $Xy$ yönü $-\delta$, $XZ$ kolundaki $p$ için $Xp$ yönü $X+\beta$ olsun. $0<\delta<Z$, $0<\beta<Y$ kap açısından gelir. İki koldaki etiketlerin $X$'te oluşturduğu açı daima $60^\circ$'den büyüktür.

$XY$ kolunda $y$'den daha dış bir $z$ için $yz$ yönüne $\gamma$ diyelim. $X,y,z,Y$ sırasından
$$
 -\delta<\gamma<\arg(yY)<15^\circ.
$$
Son eşitsizlik, $X$'ten $yY$ doğrusuna uzaklığın $r_y$'yi aşmaması, $r_y<|XY|/4$ ve $\sin 15^\circ>1/4$ ile gelir. $yY$ yönü dar açıdadır. Ayrıca $0<\delta+\gamma<90^\circ$, çünkü $\angle Xyz$ geniştir. Yansıtınca diğer kolda da aynı kısıtlar geçerlidir.

## 2. Bir tekrarın geri dönüşü

$p$ diğer kolda, $y,z$ aynı kolda ve $y$ önce olsun. Şunları varsayalım.
$$
                  r_p\le r_y<r_z,\qquad |py|=|pz|.             \tag{4}
$$
Bu kez
$$
 \boxed{|yp|>r_y\quad\text{ve}\quad
          |yp|<|yp'|\quad(p'\text{, }p\text{'nin kolunda daha dışta}).}   \tag{5}
$$
İspat için önce $X$'i orijine alın. (4) kare farkı doğrusal olduğundan, $e=(z-y)/|z-y|$ ile
$$
 r_p\cos(X+\beta-\gamma)=p\cdot e
         =y\cdot e+|z-y|/2>r_y\cos(\delta+\gamma).
$$
İki açı da $(0,\pi)$ içinde, sağda kosinüs pozitif ve $r_p\le r_y$. Bu nedenle
$$
 \delta>X+\beta-2\gamma,\qquad \delta>30^\circ+\beta,
 \qquad \beta<30^\circ .
$$
Sonuncuda $\delta< Z\le X$ kullandık. $X+\delta>90^\circ$ nedeniyle $|yp|>r_y$.

Şimdi koordinatları yansıtıp döndürerek $XZ$ yönünü sıfır yapın. $Xp$ yönü $-\beta$, $Xy$ yönü $X+\delta$ olur. $p'$ daha dışta olursa $pp'$ yönü $\eta$ için $-\beta<\eta<\arg(pZ)<15^\circ$. Birim $u=(p'-p)/|p'-p|$ alalım. O zaman
$$
 p\cdot u=r_p\cos(\eta+\beta)>r_p/\sqrt2.
$$
$\eta\le0$ ise $X+\delta-\eta\in(90^\circ,180^\circ)$ ve $y\cdot u<0$. $\eta>0$ ise
$$
 y\cdot u=r_y\cos(X+\delta-\eta)
 \le r_y\sin\eta\le r_y\sin\arg(pZ)\le r_y r_p/|XZ|< r_p/3.
$$
Son adımda $r_y<b_X/3\le |XZ|/3$. İki durumda da $p\cdot u>y\cdot u$. Dolayısıyla $|yp'|^2-|yp|^2=2|p'p|(p-y)\cdot u+|p'p|^2>0$. Bu (5)'tir.

## 3. Çifte saymadan toplama

İki kolun $X$ dışındaki nüfusu $a,c$ ve aynı yarıçapı kullanan karşılıklı çift sayısı $z$ olsun. Her kolda $r$ sıkı arttığı için $D_X(V)=a+c-z$.

Bir koldaki $i$'inci merkez $p$'den, $X$ dahil daha içerideki $i$ hedefi alın. Sıkı farklı ve $r_p$'yi aşmayan uzaklıklar verirler. İkinci grup olarak diğer koldaki $r_y\ge r_p$ hedefleri ekleyin. Aradaki $X$ açısı $60^\circ$'den büyük olduğundan tümü $r_p$'den kesinkes uzaktır. Karşılıklı her çift bu işlemde bir kez, eş yarıçaplı çiftler iki kez seçilir.

İkinci grupta aynı uzunluğu veren hedefleri kendi kollarında içten dışa okuyun. Her grubun son hedefini tutup, önceki her $y$ için bir kayıp yazın. Bir kayıpta daha dışta $z'$ ile (4) geçerlidir. Öyleyse bu kaybı **$y$ satırında $p$ hedefini ekleyerek** telafi edebiliriz.

* (5)'ten $|yp|>r_y$, yani ilk grup ile çakışma yok.
* Gerçekten $r_p<r_y$ ise $p$ ikinci grubun dışındadır ve oradaki tüm hedefler $p$'den daha dışta olduğundan (5)'le çakışma yok.
* $r_p=r_y$ olursa $p$ zaten ikinci gruptadır. Bu özel durumda ayrıca ekleme yapmayın. İlk sayımdaki $z$ adet fazla sayımı kullanın. Bir eş yarıçaplı çift her iki yönde de kayıp olamaz. Çünkü (5)'teki ikinci eşitsizlik ters yönde kaybı dışlar.
* Aynı $y$ için farklı iki telafi isteği gelirse, içteki $p$'ye (5)'i uygulayarak $y$'de farklı değerler olduklarını görürüz.

Sonuçta iki koldan toplam en az
$$ a(a+1)/2+c(c+1)/2+ac=\binom v2 $$
ve ayrıca $X$'ten $a+c-z$ katkı var. İki kolda ortalama alırsak $a+c-z\ge\max(a,c)\ge(v-1)/2$. Bu (1) sonucunu verir.

## 4. Dış hedeflere aktarım

$X$'e yakın olmayan $b$ hedef için, her $p\in V$'de bunlara giden uzaklıklar $2b_X/3$'ten kesin büyüktür. $V$ içindeki uzunluklar (3) ile $2b_X/3$'ten küçüktür. Ayrıca $V$, çevre sırasında bir aralıktır. $XY$ üzerinde $X$'e uzaklık kesin artar ve $Y$'ye uzaklık kesin azalır. Dolayısıyla $X$'e yakın ve $Y$'ye uzak olma koşulu baştan bir aralık belirler. Bu yayda $Z$'ye yakınlık zaten imkânsızdır. Diğer kolda da bu geçerlidir.

İki dış hedef için $V$ içinden en fazla bir eşuzak merkez olabilir. Hepsi iki dış hedefin kirişinin aynı açık yanındadır. Aynı yandaki iki tanığın kirişe daha yakın olanı üçgen içinde kalırdı. $j$ üyeli bir uzaklık sınıfı $j-1$ tekrara karşılık en az $j-1$ çift içerir. Dolayısıyla tüm $V$ satırlarında $b$ dış hedeften gelen farklı uzaklıkların toplamı $vb-\binom b2$'den az olamaz. Bunu (1)'e ekleyip $v$'ye bölerek (2)'yi buluruz.

Özellikle $b(v-b+1)\ge v(h_X-v)+1$ ise (2) doğrudan $K\ge n/2$ verir. $h_X=v\ge n/2$ durumunda $b\ge2$ (diğer destekler dışarıda) ve $v\ge b$ olması yeterlidir.

## 5. İlk yarı hesabına bağlantı

[Önceki tanımlarda](../paralel44/ISPAT.md) $m=\lfloor n/2\rfloor$, $h=h_X$ ve $W_p=3A_p(m)-m+H_p+2S_p$ alınsın. Bütün $V$ hedefleri her $p\in V$ için diğer $b$ hedeften kesin yakın olduğundan $A_p(h)\ge D_p(V)+1$. Ana sayımın (3) bağıntısıyla
$$
 \sum_{p\in V}W_p\ge \frac32 v^2+v\big(1-h-(h-m)_+/2\big)-\frac32.
$$
Bu sağ taraf yalnız $X$'e yakın etiketlerin katkısı için bağımsız alt sınırdır. İleri ve geri yöndeki daha önceki ödemelerle aynı etiket iki kez kullanılamaz. Diğer iki desteğe yakın etiketlerle $V$ ayrık olduğundan onların payları korunabilir.

**(d)** Denetim kodu · Kayıt. İlk yol köşelerin çevre sırası ile tam karesel uzaklıkları, ikinci yol Gram verileri ile merkezi ters yöndeki geri ödeme engellerini inceler. Genel ispatın sayısal sınamaya bağımlılığı yoktur.

## 6. Tekrar gerçekten gerçekleşebilir

**(a,d)** Denetimde yuvarlama gerektirmeyen iki örneği kaydedelim. $(a,b)$ fiziksel $a+\mathrm i\sqrt3\,b$ noktası anlamına gelsin, aşağıdaki çarpımlar karmaşık çarpım. $X=0$, $Y=1$, $Z=(1/2,1/2)$,
$$
 G(t)=\left(\frac{1-3t^2}{1+3t^2},\frac{2t}{1+3t^2}\right),\quad
 y=(3/50,-3/50)G(1/25),\quad p=(3q/50,3q/50)G(1/500),
 \qquad p'=(13/200,13/200)G(19/10000).
$$
$(q,w)=(1,43)$ veya $(99/100,44)$ seçip $D=(1,w/1000)$,
$$
 z=y+2\frac{D\cdot(p-y)}{D\cdot D} D
$$
alın. Çevre sırası $X,y,z,Y,Z,p',p$. Burada iç çarpımda ikinci bileşenlerin çarpımı 3 ile çarpılıyor. Her iki örnekte $|py|=|pz|$. İlkinde $r_y=r_p$ ve ek ödeme yapmaya çalışmak hatalı olur, §3'te o duruma ayrılan düzeltme gereklidir. İkinci örnekte $r_y>r_p$ ve $y$ satırından ek ödeme gerçekten geliyor. Her iki durumda $|yp|<|yp'|$. Üretici tam kesir kullanıp ortak payda ile ölçekliyor. Birinci kod tüm artan indis üçlülerini, ikinci kod destek doğrularını ve Gram verilerini kullanıyor. İki örneğin yansımaları da denetim listesinde.

**Kapsam.** Bu örnekler #982'ye karşıörnek değildir. Buradaki iç hesap genel katsayının iyileştirilmesinde kullanılıyor.

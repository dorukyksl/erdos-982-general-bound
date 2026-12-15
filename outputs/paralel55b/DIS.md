> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# Dış hedeflerin kendi gözlemleriyle her n için 411/1000

15 Aralık 2026 · B kolu · Yazılı ispat adayı

**(a,c,d)** Sıkı dışbükey düzlem konumundaki $n\ge3$ noktada $K$ bir köşeden öbürlerine görülen en büyük farklı pozitif Öklid uzaklığı sayısı olsun.
$$
                     \boxed{ K\ge\left\lceil \frac{411}{1000}n-\frac12\right\rceil. }      \tag{1}
$$
Baş katsayı **%41,1**. (b) İlave adlı bir dış teorem öncülü gerekmiyor. Yazılı ispatın tümü Lean'de ya da dış hakem tarafından doğrulanmadı.

İki yeni girdi var. Bir dış hedef çiftinin orta dikme payı, önceki dış kotada yakın merkeze ve yakınlar arasındaki kenara ayrılmıştı. Dış hedeflerin kendileri de az uzaklık görmek zorunda olduğu için, uygun yönde okunan kendi satırları aynı paydan önemli bir miktarı zorunlu olarak tüketir. İkinci girdi en büyük açıda ilk birkaç merkezin ne kadar ortak uzunluk saklayabileceğini, bütün özel noktaların ortak seçimiyle birlikte saymaktır. Aynı turdaki iki yönde kayıp ispatını burada kullanmıyoruz.

## 1. Geometrik başlangıç

$n=3$ doğrudan. $4\le n\le45$ iken [komşu sıraları hesabı](../paralel42_uclu/ISPAT.md) ile $K\ge2n/5$ yeter. Bundan sonra $n\ge46$ ve
$$
          2n/5\le K<C=cn-\tfrac12,\qquad c=411/1000
$$
varsayalım.

[Destek geometrisi §2](../paralel44/ISPAT.md) ile en küçük çevreleyen çemberde karşılıklı temas çifti varsa bir uçtan yarı sonucu vardır. Yoksa çevrel merkezini içinde tutan üç temas seçin. Üçgen dar açılıdır. En büyük açı ve etiket $X$, diğerleri $Y,Z$. İki destek arasındaki üçüncüyü içermeyen sınır yolunda her üç köşe için orta açı geniştir. Her köşeden aynı yönde ilerledikçe uzaklıklar sıkı artar.

Bir destek $P$ için yakın köşeler $P$'ye uzaklığı üçgenin $P$ yüksekliği $b_P$'den kesin küçük olanlar, uzak köşeler de kalanlar. Karşı yaydaki hiç kimse $P$'ye yakın değildir. $P$'yi başlangıç alıp iki kola gidilince yakın etiketler başlangıç parçaları oluşturur. Desteğin kendisi dahil yakın sayısı $h=1+t_1+t_2$, burada $t_i$ iki koldaki yakın boylar. Uzak ya da **dış** hedef sayısı $b=n-h\ge2$.

Bir merkezden $b$ dış hedefe görülen farklı uzunluk sayısına $d_p$ diyelim. İki koldan birinde $t$ yakın köşe varsa $q_0=P$ ve $q_i$ desteği izleyen $i$'inci etiket olsun. O zaman
$$       d_P\le K-\max(t_1,t_2),\qquad d_{q_i}\le K-t+i.           \tag{2}$$
Çünkü $q_i$'den ileri yakın $y$ için, herhangi bir dış $z$ ile çevre sırası $P,q_i,y,z$ ya da tersidir. Kesişen köşegenlerin büyük toplamı $|Py|+|q_i z|>|Pz|+|q_i y|$ verir ve $|Py|<|Pz|$. Bu $t-i$ uzunluğun hiçbiri dış hedeflerde görülemez. Merkez $P$ için doğrudan yakınlık yeterlidir.

## 2. Dış çiftlerin kendi satırlarından gelen yeni bedel

Dış etiketleri yakın aralığının hemen sonrasından başlayarak $x_1,\ldots,x_b$ çevre sırasında yazın. Bir $x_i,x_j$ çifti için $i<j$ olsun. Çevre üzerinde $x_i$'den $x_j$'ye hiçbir yakın etiket içermeden giden açık yay dışındaki **öteki açık yayda** orta dikme tam bir kez kesişir. Çünkü hedefler doğrunun karşı taraflarındadır ve doğru bir destek doğrusu değildir. Kare uzaklık farkı gözlem noktasında afin olduğundan kesişim ya bir köşede eşuzaklık, ya bir açık kenarda iki köşe arasında sıkı sıra değişimidir. Her hedef çiftine öteki yaydaki bu tek hakkı verelim. Toplam $\binom b2$.

Bütün yakın merkezlerdeki dış eşuzaklık çiftleri ve yakın aralığın iç kenarlarındaki sıkı dış terslikler bu hakları kullanır. Şimdi ayrıca **dış merkez** $x_l$'nin yalnız ileri dış hedeflerine bakın. $b-l$ hedef en fazla $K$ uzaklığa dağılır. En az $(b-l-K)_+$ eşuzak çift vardır. Gerçekten $r$ üyeli bir sınıf $\binom r2\ge r-1$ çift verir. Aynı merkezin yalnız geri dış hedeflerinde de en az $(l-1-K)_+$ çift vardır.

Her iki sayımdaki bir çift $x_i,x_j$ için $l<i<j$ ya da $i<j<l$. Dolayısıyla $x_l$ de tam olarak yakınların kullandığı öteki açık yaydadır. İki farklı dış merkezde bu aynı çift kullanılamaz. Tek bir dış satırda seçilen ileri ve geri aileler ayrıktır. Bir ileri bir geri hedefi olan eşitlikleri hiç istemiyoruz. $s=(b-K)_+$ ile böylece yakınların erişemeyeceği en az
$$
            \sum_{l=1}^b\big[(b-l-K)_++(l-1-K)_+\big]=s(s-1)        \tag{3}
$$
hak vardır. $K$ burada gerçek uzaklık sayılarının en büyüğüdür ve tamsayıdır.

## 3. Her desteğin yakın sayısı

**İddia.** $h<387n/1000$.

Aksine $h\ge387n/1000$ olsun. O halde $b\le613n/1000<2K$ ve $u_0=K-(h-1)/2\ge1$. Dış karşılaştırma kotası §1 içindeki trapez hesabını uç terimlerinin ikisini de tutarak verelim. $\ell=1,2$ düzeyinde bir $d_p$ satırının dış sınıf boyları $r$ ise
$$
   \sum_r(r-\ell)_+\ge (b-\ell d_p)_+,\qquad
   \sum_{\ell=1}^2\sum_r(r-\ell)_+\le\sum_r\binom r2 .
$$
Her kol için $f_\ell(x)=(b-\ell(K-t+x))_+$. Desteğin her düzeydeki dış bedelinden iki kola birer yarım başlangıç verilmesi (2) ile mümkündür. Uçları birleştiren doğrunun integrali dışbükey fonksiyonun integralinden küçük olamaz. Böylece
$$
 \tfrac12 f_\ell(0)+\sum_{i=1}^{t} f_\ell(i)
 \ge \int_0^t f_\ell(x)\,dx+\tfrac12 f_\ell(t)
 =\frac{(b-\ell(K-t))_+^2-(b-\ell K)_+^2}{2\ell}+\tfrac12(b-\ell K)_+ .
$$
$t=0$ da geçerlidir. Sondaki sabit tutar $\ell=1$ düzeyinde iki kolda toplam $s$ verir.

Açık kenar $q_{i-1}q_i$ üzerindeki dış terslik sayısı en az $b+1-d_{q_{i-1}}-d_{q_i}$. İki merkeze göre sıra ikilileri farklıdır. Aksi halde aynı açık taraftaki iki hedefin iki çembere birlikte ait olması gerekirdi. Her terslikten bir hedef atıldığında kalan ikililer koordinat toplamları sıkı artan bir zincir oluşturur. Bu zincirin boyu en çok $d_{q_{i-1}}+d_{q_i}-1$. Dolayısıyla (2) ile bu kenarda en az $f_2(i-1)$ terslik vardır. Sol uç toplamı en az $f_2$'nin integralidir.

Üç integrali kol boylarında dışbükey oldukları için iki kolda da $t=(h-1)/2$ alın. $b<2K$ ile iki kolun yakın payı en az
$$
               (b-u_0)_+^2-s^2+s+(b-2u_0)_+^2.
$$
Buna (3)'ü ekleyince negatif terim tamamıyla silinir ve
$$                 (b-u_0)_+^2+(b-2u_0)_+^2\le b(b-1)/2 .          \tag{4}$$
Oysa $u_0<cn-h/2\le435b/1226$. (4)'ün solu eksi sağı en az
$$                       879b^2/1503076+b/2>0 .$$
Bu her destek için iddiayı kanıtlar.

## 4. En büyük açıda üç ayrı iç seçim

$P=X$. $h,t_1,t_2,b$ artık bu destek için alınır. Yalnız $X$'e yakın köşe sayısı $u$ olsun, $X$ dahildir. Her kolda bu özel etiketler ilk $v_i$ yerde olsun. $d_i=t_i-v_i$ dışındaki uç desteğe de yakın olanların sayısıdır. Bu bölümde $d_1,d_2$ kol sayılarıdır, dış uzunluk sayısına indis olarak yalnız merkez harfi koyacağız. $d=h-u=d_1+d_2$.

[Destek geometrisinde](../paralel44/ISPAT.md) her köşenin en az bir desteğe yakın olduğu gösterilir. §3 ile
$$
             u\ge n-h_Y-h_Z>226n/1000,\qquad d<161n/1000.        \tag{5}
$$
Özel etiketlerin merkez olduğu satırlarda dış hedeflerde bulunmayan uzunluk sayılarının toplamı $L$. Üç alt yük kullanacağız.

1. Desteğin kendi satırında en az $(h-1)/2$ farklı yakın pozitif uzunluk vardır.
2. Özel $p_i$ satırında kendi kolunda geriye, $X$ dahil, $i$ adet farklı uzaklık vardır. İki koldan birer özel etiketi birleştiren her sırasız kirişin uzunluğunu da iki ucun **tam birine** yazabiliriz. Yazılanlar her satırda kendi aralarında ve o satırdaki geri uzunluklardan ayrıdır. Bütün bu kayıtlar dış hedeflerden ayrıdır.
3. Özel $p_i$ satırında kendi yakın kolunda ilerideki $t-i$ hedef (2) gereği farklı ve dış hedeften ayrık uzunluklar taşır. İkinci maddeyle kesişebilirler. Her satırda iki yükün **büyüğünü** almak güvenlidir.

**İkinci maddenin geometrisi.** [İki kol leması §§1–3](../paralel45_sira/ISPAT.md) ve [önceki ortak yarıçap hesabı §3](../paralel51/GENEL.md) gerekli kapsamı verir. Burada her özel $p$ için $r_p=|Xp|<b_X/3$ ve kendi destek kirişinin uzunluğunun dörtte birinden küçüktür. Bu nedenle iki özel arasındaki uzunluk $2b_X/3$'ten küçük, dış hedefe olan uzunluk bundan büyüktür. Karşı kolun iki özel üyesi $p,y$ için $r_p\le r_y$ olsun. $|py|>r_p$ çünkü aralarındaki açı $60^\circ$'den büyüktür. $p$'de aynı değeri $y$'nin ilerisindeki hiçbir **özel** hedef taşımıyorsa bu kirişin uzunluğunu $p$'ye yazın. Aksi halde anılan lemmanın (5) eşitsizliği $|yp|>r_y$ ve $p$'nin ilerisindeki her özel $p'$ için $|yp'|>|yp|$ verir. Bu defa $y$'ye yazın. Eşit yarıçapta da iki yönden biri başlangıç seçilebilir. Her kayıt, atandığı merkezden bakınca diğer koldaki son özel temsilciyi kullanır, bu yüzden farklı kirişler o merkezde aynı değeri veremez.

Desteğe ve ikinci maddeye ait toplam en az
$$             (h-1)/2+\binom u2=(u^2+d-1)/2. $$
İlk $k_1\le v_1$ ve $k_2\le v_2$ özel konumun ücretlerini üçüncü maddeyle değiştirelim. Kaybedilebilecek karşı kol uzunlukları en çok
$$                 k_1v_2+k_2v_1-k_1 k_2 $$
adettir. Gerçekten en az bir ucu bu başlangıçlarda olan sırasız kiriş sayısı budur. İki ucu da seçilmiş bir kirişin iki kere kaybı yoktur. Geri ve ileri uzunlukların farkı da eklenince net artış en az
$$      k_1(t_1-v_2-k_1-1)+k_2(t_2-v_1-k_2-1)+k_1 k_2 .          \tag{6}$$
$k=\lfloor(d-1)_+/2\rfloor$, $k_i=\min(k,v_i)$. $2k\le u-1$ olduğundan en fazla bir kesim kısalır. İkisi de $k$ ise (6) tam $k(d-k-2)\ge d^2/4-d$ eder. Bu son eşitsizlik $d=0$ ve $1$ için doğrudan, diğerlerinde $k$'nin $(d-2)/2$'ye en yakın tamsayı oluşundan gelir.

Örneğin $v_1<k$ ise (6)'nın $k(d-k-2)$'den kaybı
$$                     (k-v_1)(d_1-v_2-1) $$
olur. Pozitifse iki çarpanın toplamı $k+d_1-u\le3d/2-u<31n/2000$. Çarpım en çok $(31n/4000)^2$. Öbür kolda aynıdır. Böylece
$$
        \boxed{ L\ge u^2/2+d^2/4-d/2-1/2-(31n/4000)^2 .}          \tag{7}
$$

## 5. Aynı dış haklara ikinci uygulama

$b=n-h>613n/1000>K$ artık kesindir. $u$ özel merkez ardışık bir aralıktır. $U$ bu merkezlerden dış hedeflere farklı uzaklıkların toplamı olsun. Önce iç seçimlerden $U\le uK-L$. Her özel merkezde $r$ üyeli dış sınıftan $\binom r2\ge2r-3$ eşuzaklık, her iki ardışık özel merkezde de §3'teki dış terslik sayımını alın. Bunların toplamı en az
$$
 2ub-3U+(u-1)(b+1)-2U+d_{\rm ilk}+d_{\rm son}
 \ \ge\ 3ub-5uC+5L-b+u+1 .                                      \tag{8}
$$
Burada $d_{\rm ilk},d_{\rm son}$ ilk ve son özel merkezden görülen dış uzaklık sayılarıdır ve en az birdir.

Kalan $d$ yakın merkez özel aralığın iki yanında bulunur. Bu merkezlerde sadece (2)'nin ilk düzeyini kullanıyoruz. Her kolda $v_i$'den sonraki $d_i$ merkezden en az $d_i(b-C)+\binom{d_i}2$ eşuzaklık çıkar. İki kolda toplam
$$
                 d(b-cn)+(d_1^2+d_2^2)/2\ge d(b-cn)+d^2/4 .       \tag{9}
$$
Son olarak (3)'ün dış merkezlerde ayırdığı miktar
$$              (b-K)(b-K-1)\ge (b-cn)^2-1/4.                    \tag{10}$$
Çünkü $b-K-1/2>b-cn>0$. (8), (9), (10) merkez ve açık kenar olarak ayrık, ayrıca her sırasız dış hedef çiftinin tek hakkından ödenirler. Bu üç alt ifadenin toplamı $\binom b2$'yi aşmamalıdır. (7)'yi koyup sağ tarafı çıkarınca
$$
 0\ge F(n,h,u)+G(n,h,u)-5(31n/4000)^2 ,
$$
$$
 \begin{aligned}
 F&=h^2+411hn/1000-5hu-153079n^2/1000000+89nu/250+4u^2,\\
 G&=-2h-n/2+6u-7/4 .
 \end{aligned}                                                    \tag{11}
$$
$u\ge113n/500$ ve $h<387n/1000$ ile $F$'nin $u$'ya göre türevi en az $229n/1000>0$. Bu yüzden
$$
 F\ge F(n,h,113n/500)
      =(h-719n/2000)^2+9763n^2/4000000 .
$$
Ayrıca $G\ge41n/500-7/4$. (11)'in sağı en az
$$                34247 n^2/16000000+41n/500-7/4>0 $$
oldu. Bu, $n\ge46$ varsayımıyla çelişkidir. Böylece (1) bütün boyutlarda çıkar. $\square$

## 6. Durum

**(c,d)** Doğrudan sayım ve simgesel açılım · Ayrı hesap · Denetim kaydı

Önceki dış karşılaştırma testinde $x_l$ dış merkezinin kendi sırasından zorunlu dış ücret yoktu. Yeni sınamada tüm çiftler daha uzunluğu sayılmadan önce hangi açık yolda olay verdiklerine göre ayrılıyor. Özel bloktaki iki uçtan yön verilen karşı kirişlerin tamsayılı kesimle ne kadar kaybedilebildiği de ayrı sınanıyor. Bu ücretler ilk üç desteğin tamamından tek tek alınsa da son (8)–(11) toplamı yalnız en büyük açının dış hedefleri içindir. Başka iki desteğin bütçeleri bu son hesaba eklenmedi. Genel %42 ve yarı ispatı açık.

Çalıştırma · Dış kota sürücüsü. Simgesel açılım, kalan katsayılardan bağımsız olarak $0,1,-1$ değerlerinden interpolasyonla karşılaştırıldı.

* 70.036 yerel boy ve yarıçap sayısı düzeninde (2) kullanıldı. İlk program köşe ile açık kenar ücretlerini açık listelerde toplar, ikinci program iki kesilmiş doğrusal dizinin kapalı toplamlarını alır.
* 273.415 küçük yön verme ve kesim düzeninde ilk kod her karşı kirişe uç atar. İkinci kod satırdaki giriş sayılarının binom çokluklarıyla bütün atamaların toplamını bağımsız hesaplar. 4.724 düzende başlangıç kesimlerinden biri gerçekten kısalır.
* Düzgün $16,32,64$-genlerde bir temas sabitken bütün 591 sıralı dar temas üçgeni kullanıldı. İlk yöntem yarım açıdan başlayan dışa yuvarlanmış tamsayı aralıklarıyla kirişleri karşılaştırır. Her dış etiket aralığı için açık kenar ve eşuzaklık olaylarını doğrudan ayırır. İkincisi rasyonel sinüs serileri ve $3{,}141592653589793<\pi<3{,}141592653589794$ ile yakınlıkları, simetri eksenleri ve eksik dış yansımalarla olay sayılarını bulur. Her iki yöntemde dış merkez köşe ücretleri toplamı $64+1890+38962$ oldu. Özel blok hesabında da her iki sayı aynı çıktı. Bunlar karşıörnek değildir.

Denetimin ilk sürümünde sürücü adı standart Python modülü dis ile çakıştı ve değiştirildi. İkinci hesapta önceden yarıya bölünmüş bir üst kayıp katsayısını ve kesilmiş doğrusal dizinin sıfır indisini düzelttim. Bütün sonuçlar yeniden çalıştırıldı. Geometrik ispat geneldir, tamsayı testlerinin sınırını varsaymıyor.

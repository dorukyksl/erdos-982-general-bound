> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# Etkin kirişin iki uçta devamı ve üç adımlı eşleme sınırı

15 Aralık 2026 · A kolu · Yazılı ispat adayı

**(a,c,d)** 54. turun ikinci durumunda bir merkez $p$ tam bir destek yayı üzerinde, $z$ dışarıda. Bu notta, merkez en büyük açıya özel ve iç eş geride olduğunda, **hem iç hem dış eşin kendi satırındaki devamını** belirliyoruz. Açık sorunun genel yarı sonucuna veya her boyutta %42 ispatına henüz ulaşılmadı. (b) Yeni bir dış teorem öncülü kullanılmadı.

## 1. Geometri ve yön

En küçük çevreleyen çemberin merkezini içinde tutan dar açılı $PRS$ temas üçgenini seçin. Karşılıklı iki temas varsa yarı sonucu zaten var. Büyük harfler gerektiğinde açılarını da göstersin. $PR$ yayı üçüncü desteği taşımayan sınır yoludur. $X$ bir en büyük açı, $b_P$ desteğin kendi karşı kenarına yüksekliği. Bir etiket $P$'ye uzaklığı $b_P$'den kesin küçükse yakın, yalnız oraya yakınsa özel olsun. [Destek geometrisi §2](../paralel44/ISPAT.md) ile tam bir destek yayında üç köşeden ortadakinin açısı geniştir ve her köşeden iki yönde de uzaklık kesin artar. $r_a=|Pa|$ yazın.

$P,R$ arasında iç köşe $p$, $PS$ kolunda iç etiket $z$ olsun. Şu koşula etkinlik diyelim.
$$                       |zp|\le\min(r_p,|Rp|).                      \tag{1}$$
Koordinatları $P=(0,0)$ ve $R$ sağda yatay, $PR$ yayı üst tarafta olacak şekilde seçin. Gerekirse yansıtın. Açıları
$$
 \delta=\angle pPR,\qquad \psi=\angle pRP,\qquad
 \theta=\angle zPR>P
$$
olarak alın. $z$ alt tarafta ve $\angle pPz=\theta+\delta<90^\circ$. Bu son eşitsizlik ve
$$        \rho=r_z/r_p\le2\cos(\theta+\delta)                     \tag{2}$$
doğrudan (1)'den gelir.

**Sıra leması.** $P\ge60^\circ$ iken, $z$ merkezinde $p$'nin uzaklığına tam $PR$ yayından başka etiket katılamaz. Dahası $p$ öncesindeki her etiket daha yakın, sonrasındaki her etiket daha uzaktır.

**Tur 56 düzeltmesi.** Önceki sürüm $|pz|\le r_p$ eşitsizliğinden $\angle Ppz\le90^\circ-\theta-\delta$ çıkarıyordu. Bu hatalıdır. Eşit kenarlarda tepe açısı $180^\circ-2(\theta+\delta)$ olur. Aşağıdaki açı hesabı önceki paragrafı değiştirir.

Önce $p$'den sonra $q$ gelsin. Bu yönde $P\ge45^\circ$ yeterli. $\omega=\angle Pzp$, $\alpha=\theta+\delta$ alın. $|pz|\le |pP|$ nedeniyle $\omega\ge\alpha$. Ayrıca $|Rp|\ge |pz|\ge r_p\sin\alpha$ ile
$$
   \sin\psi=\frac{r_p\sin\delta}{|Rp|}
          \le\frac{\sin\delta}{\sin(\theta+\delta)}<\cos\theta.
$$
Son adım $\cos\theta\sin(\theta+\delta)-\sin\delta=\sin\theta\cos(\theta+\delta)>0$ ile gelir. $\psi$ dar, dolayısıyla $\psi<90^\circ-\theta<\theta$. Işın sırası ve üçgen açı toplamı ile
$$
             \angle zpq\ge\angle zpR=\theta+\omega-\psi .
$$
$\psi\le\delta$ ise bu en az $2\theta>90^\circ$. $P\ge60^\circ$ ise $\psi>\delta$ durumunda bile $2\theta+\delta-\psi>3\theta+\delta-90^\circ>90^\circ$ yeter.

Geriye ilk yönün $45^\circ\le P<60^\circ$ ve $\psi>\delta$ durumu kaldı. $|pz|\le|Rp|$ ve sinüs teoremiyle
$$
 \sin\omega\ge\frac{\sin\psi\,\sin(\theta+\delta)}{\sin\delta}>\cos(\theta-\psi).
$$
İkinci eşitsizlikte iki tarafın farkını $\sin\psi$'ye bölün. Sonuç
$$
 \cos\theta(\cot\delta-\cot\psi)+(\sin\theta-\cos\theta)(\cot\delta-1)>0
$$
olur, çünkü $\delta<\psi<90^\circ-\theta<45^\circ$. Böylece $\omega>90^\circ-\theta+\psi$. Her durumda $\angle zpq>90^\circ$, yani $|zq|>|zp|$.

Şimdi $r_p\le|Rp|$ ve $q$ daha önce olsun. $\psi\le\delta$ ve $e=(q-p)/|q-p|$ yön açısı $\pi-\beta$ ile $-\delta\le\beta\le\psi$. Alt sınır $pP$'den, üst sınır $pR$'nin ters doğrultusundan gelir. $\cos(\theta-\beta)>0$ ile
$$
 (z-p)\cdot e/r_p=\cos(\delta+\beta)-\rho\cos(\theta-\beta)
         \ge-\cos(2\theta+\delta-\beta)>1/2.
$$
Çünkü $120^\circ<2\theta+\delta-\beta\le2(\theta+\delta)<180^\circ$. $|pq|\le r_p$ olduğundan kareleri açınca $|zq|<|zp|$. $q=P$ için de sıkılık korunur.

$r_p>|Rp|$ halinde $PR$ orta dikmesinin aynı yayla kesişimi $o$ olsun. Yerel disk testi §1 ile (1), $o$'da ve $o$ ile $p$ arasındaki her noktada sürer. $o$ bir köşe değilse bulunduğu kenara ekleyin. Önceki iki açı hesabında kullanılacak zayıf yön sırası ve $|oq|\le|oP|$ hâlâ geçerlidir. Gerçekten $o$'dan önceki $q$ için $\angle Pqo$ en az bir sonraki yay köşesiyle alınan geniş açıdır, $q=P$ doğrudandır. $o$ için $\theta>P$ sıkı kalır. Önceki hesap böylece $o$'dan önceki her etiketin $z$'ye $o$'dan yakın olduğunu verir. $o$'dan $p$'ye kadar ilerlerken her etkin merkezden sonraki etiketlerin $z$'ye uzaklığı ilk hesapla kesin artar. Lemma çıkar.

## 2. Geri eş, ileri dönüş

Bundan sonra $P=X\ge R,S$, $p$ ise $P$'ye özel olsun. $x$ aynı $PR$ yayında, $p$ öncesinde ve $x=P$ mümkün. Şu kayıtları alıyoruz.
$$                         |px|=|pz|=d .                             \tag{3}$$
$z$, tam $PR$ yayının dışındadır. [Özel yarıçap hesabı](../paralel45_sira/ISPAT.md) ile
$$                  r_p<b_P/3,\qquad r_p<|PR|/4.                  \tag{4}$$
Dolayısıyla $d\le r_p<|Rp|$, $r_z\le2r_p<b_P$. Yani (1) geçerli ve $z$ zorunlu olarak diğer $PS$ kolundadır. Bu notun kalanı iki kol yer değiştirdiğinde de geçerlidir.

**Dış uç.** $z$'de $p$ ile aynı uzunlukta başka hedef varsa tam bir tanedir, $w$ ile gösterelim. Gerçekten sıra leması $PR$'yi dışlar. $r_z+d<b_P$ olduğundan $SR$ de mümkün değildir. $r_z<d$ sıra lemasının $P$ etiketinde uygulanmasıdır. $PS$ üzerinde $z$'den öncekiler daha kısa, sonrakiler kesin artandır. $w$ mutlaka $z$'den sonra gelir. $P,p,w,z$ dörtgeninde köşegenlerin büyük toplamı $r_w+d>r_p+d$ verir.

**İç uç için açıklık.** Şunu ispatlayalım.
$$                            r_x+r_z<d .                           \tag{5}$$
$D=d/r_p$ yazın. (2) ile $0<\rho<1$ ve $1-\rho\ge1-2\cos(\theta+\delta)>0$. O halde
$$
 2D-1-\rho
 =\frac{3(1-\rho)^2+4\rho(1-2\cos(\theta+\delta))}{2D+1+\rho}
 \ \ge\ 1-2\cos(\theta+\delta)\ \ge\ \sqrt3\sin\delta .
$$
İlk adımda $D\le1$ kullanıldı. Öte yandan (4) ile $|pR|>3r_p$ ve $\sin\psi<\sin\delta/3$. $\delta,\psi<30^\circ$. $px$ ile $pP$ arasındaki açı en çok $\delta+\psi$ olduğundan
$$
 \frac{r_x}{r_p}
 \le 1-D+2\sin((\delta+\psi)/2)
 \le 1-D+\frac{\sin\delta+\sin\psi}{\cos15^\circ}
 <1-D+\sqrt3\sin\delta .
$$
İlk eşitsizlik, $pP$ doğrultusundaki iki birim vektörün birini $px$ doğrultusuna döndürüp uzunluğu $D$'ye indiren üçgen eşitsizliğidir. Son adım $4/(3\cos15^\circ)<\sqrt3$ ile gelir. İki hesap (5)'i verir.

Ayrıca
$$             r_x/r_p \le\frac{\cos P}{\sqrt{1+\sin^2P}+\sin P}
                              < \frac12\cos P .                    \tag{6}$$
$x=P$ doğrudan. Aksi halde $\angle Pxp\ge\pi-S$, $D\ge\sin(\theta+\delta)>\sin P$. Kosinüs teoremiyle $s=r_x/r_p$ için $s^2+2s\sin P\cos S\le\cos^2P$, sonra $\cos S\ge\cos P$ ile (6) çıkar.

**İç uç.** $x$'te $p$ ile aynı uzunlukta başka hedef varsa tam bir tanedir, $y$ yazın. $PR$ üzerinde geriye doğru bütün hedefler en fazla $r_x<d$, ileri yönde tek hedef $p$'dir. $r_x+d<b_P$ yüzünden $SR$ dışlanır. $y$ ancak $PS$ kolunda olabilir ve (5) ile $r_y\ge d-r_x>r_z$. Ayrıca (6) ile
$$ r_y>(\sin P-\cos P/2)r_p>r_p/2 .$$
$y'$ bu kolda daha sonraki herhangi bir etiketse $e=(y'-y)/|y'-y|$ için
$$ (y-x)\cdot e\ge r_y\cos R-r_x>0 .$$
Bu, $\angle Pyy'\ge\pi-R$, $\cos R\ge\cos P$ ve (6)'dan gelir. Böylece $|xy'|>|xy|$ ve teklik çıkar. $r_y\le r_p$ de zorunlu. $x=P$ iken eşitlik var. $x\ne P$ halinde $\angle xPy>P\ge S>\angle xPp$ ve $r_p>r_x$. $r_y\ge r_p$ olsaydı kosinüs teoremiyle $|xy|>|xp|$ çıkardı.

**Birlikte.** Her iki uç devam ettiğinde çevre üzerinde $P$'den başlayan iki listede
$$
 PR:\ P,\ldots,x,\ldots,p,\ldots,R,\qquad
 PS:\ P,\ldots,z,\ldots,y,\ldots,w,\ldots,S .
$$
Gerçekten
$$                     r_x<r_z<r_y\le r_p<r_w .                    \tag{7}$$
İlk eşitsizlik $r_x<r_z$ henüz (5)'ten tek başına çıkmaz. Bunun için $d>|pP|-r_z\cos P$ izdüşümle, $r_p\ge d+r_x\cos S$ ise $\angle Pxp\ge\pi-S$ ile elde edilir. Sonuncusu $x=P$ için de geçerlidir. $\cos S\ge\cos P$ olduğundan $r_x<r_z$. Bu kısa hesap $y$ veya $w$ eksikse de geçerlidir.

Uçların ikisindeki $d$ sınıfı artık tam ikilidir. Üstelik $r_x+d,r_z+d<b_P$ olduğundan o satırlarda bu sınıflar ilk $h_P$ sırasında tam biter. $h_P<n/2$ dalında ilk yarı hesabı içindeki $3-h$ katkıları birer birimdir. Bu katkıları ileri kesimlerin üzerine doğrudan eklemek doğru olmayabilir. $x$ veya $z$ için daha önce seçilmiş bir ileri sınıf olabilir.

## 3. Sıralı yolları saymak

İki $P$-yakın kol boyuna birer $P$ kopyası ekleyerek $a,b$ yazın. Dış uçta $w$ varlığıyla bütün (3) kayıtlarını, iki yön birlikte, $E$ ile sayın. İç $y$ bu bölümde gerekmiyor.

**Teorem.** $3E\le ab$.

Her kaydın $x,z,p,w$ dizisi iki renk arasında gidip gelen ve $P$ yarıçapına göre kesin artan bir yoldur. (7)'de $y$'yi silin. Eşit yarıçaplı etiketleri herhangi bir sıraya alın. $x=P$ ise kendi kolundaki $P$ kopyasını kullanırız.

Yolun her adımında kullanılan sırasız çiftler **o adımın içinde** tekrarsızdır.

* $x,z$ çifti yarıçap yönünden $x$'i tek belirler. Bu iki etikete eşuzak $p$ ancak $x$'in ötesinde aynı kolda bulunur. Kirişin aynı açık tarafında iki farklı merkez olamaz.
* $z,p$ çifti için iç eş $x$ geriye doğru tektir ve $w$ tekliği gösterildi.
* $p,w$ çifti için $z$, $PS$ kolunda $w$ öncesinde tek bir yerdedir. $pw$ kirişinin bu açık tarafındaki orta dikme kesişimi tektir.

**Genel sayım.** Toplam sırada $a,b$ elemanlı iki renk olsun. Yukarıdaki adım tekrarsızlığına sahip, renk değiştirerek kesin artan ve $j$ adım süren yol sayısı en çok $ab/j$. $j=1$ açık. Herhangi bir başlangıç parçasında renk sayıları $a',b'$. Sondan ikinci düğümü bu parçada olan yolların ilk $j-1$ adımı, tümevarımla en çok $a'b'/(j-1)$ seçenek verir. Birbirinden farklı yolların aynı ilk kısmı olamaz, çünkü ilk adımda bile tekrara izin verilmiyor. Diğer yolların son çifti son parçada olmalı ve en fazla $(a-a')(b-b')$ seçenek var. Toplam üst sınır iki ardışık kesim arasında doğrusal alınabilir. Gerçekten her adımda $a',b'$'den yalnız biri değiştiği için iki uç değerin dışbükey birleşimi geçerlidir. $a,b>0$ ise $a'/a+b'/b=2(j-1)/j$ yerine kadar ilerleyin. Bu sabit toplamda $a'b'/(ab)\le (j-1)^2/j^2$. Sonuç
$$
 \frac{a'b'}{j-1}+(a-a')(b-b')
 \le ab\left(1-\frac{2(j-1)}j+\frac{j}{j-1}\frac{(j-1)^2}{j^2}\right)=ab/j .
$$
Boş renkte sonuç doğrudan, $j=3$ ile istediğimiz çıkar. $\square$

## 4. İki indisin aynı anda geri gelmesi

Her sabit $z$ için kayıtları $p$'nin kendi kolundaki artan indisine göre okuyun. İç $x$'in ve öteki koldaki $w$'nin sıra numaraları da ayrı ayrı kesin artar. İlkinde $p$'den sonra gelen $p'$ için $x,p,p',z$ dörtgeninde köşegenlerin büyük toplamı $|p'x|>|p'z|$ verir. Dolayısıyla $x'$ daha ileridedir. İkincisinde $z$ merkezinde $|zp'|>|zp|$ sıra lemasıyla, $|zw'|>|zw|$ ise dönüşle gelir. $w,w'$ aynı kolda $z$'nin ilerisine düştüklerinden sıra zorunludur.

Sabit $p$'de değişen $z$'lere göre de $w$ kesin artar. Aynı kolda $z<z'$ verilsin. $w\le z'$ ise doğrudan. Aksi halde çevre sırası $z,z',w,p$ ve $|zw|=|zp|$ nedeniyle $|z'p|>|z'w|$ olur. Böylece $w'$ mutlaka $w$'den sonra gelir.

Her kayıt listesinde $r\ge2$ ardışık kayıt alın. $z$ sabitken bütün $x$'ler $P$ yarıçapında $z$'den küçük, bütün $p$'ler daha büyüktür. Bu yüzden herhangi bir listedeki $x$ ve $p$ toplam indis değişimi aynı kolun toplam değişiminden büyük olamaz. Diğer koldaki $w$ değişimini de ekleyin. Her pencere için, üç dizideki ilk ve son indis farklarının toplamına genişlik deyin. Bir liste için toplam genişlik en çok $(r-1)(a+b-2)$ olur. En çok $a+b-2$ liste vardır.

$B\ge3(r-1)$ bir tamsayı olsun. Genişliği $B$'den fazla pencereleri çıkarıp beşli seçimi bu kez **üç artan diziye** uygulayın. Pencereleri ilk merkez, merkezlerin $r-1$ farkı, iç eşlerin $r-1$ farkı ve ters eşlerin $r-1$ farkıyla sınıflandırın. İlk merkez kendi kolunu belirler. Bu pozitif farkların kısmi toplamları $\{1,\ldots,B\}$ içinde ayrı değerlerdir. Böylece bir grupta en az
$$
 \frac{\left(E-(r-1)(a+b-2)-(r-1)(a+b-2)^2/B\right)_+}
      {(a+b-2)\binom{B}{3(r-1)}}                                  \tag{8}
$$
ayrı dış hedef vardır. $a+b=2$ ise $E=0$ alınır. Aynı listede aynı ilk merkez birden fazla pencere veremez.

Sayı pozitifse gerçek merkezler $p_i$ ve ortak $d_j,e_j$ farklarıyla
$$
 |p_i z|=|p_i x_{u_z+d_i}|=|z w_{v_z+e_i}|,\quad
 0=d_0<\cdots<d_{r-1},\quad 0=e_0<\cdots<e_{r-1}
$$
elde edilir. Burada $x_\cdot$ ve $w_\cdot$ iki koldaki fiziksel indisleri gösterir. $v_z$ artışı sabit $p$'deki ispatla kesin. $u_z$ de tekrarsızdır, çünkü aksi halde iki ayrı dış etiket iki ortak merkezden aynı uzaklıkları görürdü. Bunlar merkez doğrusunun aynı açık tarafındadır ve iki çemberin iki ortak noktası olamaz. Başlangıç iç indisleri tekrarsız olduğu için her merkezde bu uzunluklar ayrı ve aynı düzende sıralıdır.

İç uçta da devam eden kayıtlarla sınırlandırırsak (8) aynı altailenin büyüklüğüyle geçerlidir ve her hücrede $|x_{u_z+d_i}y|$ de aynı değerdedir. $y$ için ortak indis farkı varsayılmadı.

**(c) Kapsam.** $r=5$ iken önceki tek kanat seçiminde bilinmeyen gerçek bir ters eş grubunun da aynı farklarla ilerlediği bir durum bulundu. Ancak bu, bütün $J_{\rm dön}$ için değil, burada tanımlanan en büyük açıya özel geri kayıtlardır. Beş merkez yasağı bir hücrede **aynı merkezden** iki kanada eşit uzaklık ister. Buradaki üçüncü eşitliğin merkezi $z$ olduğu için bu yasağı uygulayamayız. $E$'nin alttan zorlanması da açık.

## 5. Tam denetimler

**(d)** Dönüşü iki uçta da gerçekleştiren rasyonel örnekler, tam koordinatlar, birinci hesap, ikinci hesap, çalıştırma, çıktı. Önceki 20 merkezli denemeden fark, gerideki iç hedefin ve dış hedefin ikisinin de kendi satırlarında aynı uzunluğu tekrar etmesi ve dört ayrı grupta ardışık indislerin birlikte izlenmesidir.

İki renkli üst sınırın son kesim hesabında $2\le j\le6$ ve $2\le a+b\le11$ için her $j$'de 4.072 iki renk dizisi sınandı. İlkinde bütün diziler okunur. İkincide değeri ilk geçen adımın çokluğu iki binomla hesaplanır ve üst sınırdaki kare farkı düşülür. Beşli pencerelerin dört pozitif farkı ilkinde doğrudan, ikincide son kısmi toplamın binom katsayısıyla hesaplandı. Bunlar sonlu aritmetik denetimlerdir, yazılı genel ispatı biçimsel olarak doğrulamaz.

~~~sh
python3 -B outputs/paralel55a/tekrar.py
~~~

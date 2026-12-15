> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# İki taraftaki uzaklıkları ters uçta seçerek genel 2009/4960 alt sınırı

15 Aralık 2026 · Doruk Yüksel'in yerel Erdős 982 araştırması · Yapay zekâ destekli yazılı ispat adayı

**(a,c)** Her $n\ge3$ ve sıkı dışbükey düzlemsel $n$ nokta için $D_p$ bir köşeden görülen ayrı pozitif uzunluk sayısı, $K=\max_p D_p$ olsun. İddia
$$
          \boxed{K\ge\left\lceil\frac{2009}{4960}n-\frac12\right\rceil}.       \tag{1}
$$
Baş katsayı yaklaşık **%40,50403226**. İlk girdi yeni karşı kol sayımı §§1–2. İkinci girdi [özel iki kol ispatındaki](../paralel45_sira/ISPAT.md) yerel geometridir. Yeni adım, iki kolu ortak bir yarıçapa kadar genişletmek, bir kirişin hangi uçta sayılacağını seçerken bu yarıçapın dışındaki eşleri de dikkate almak ve böylece karşı kolun dış kısmını seçilmiş uzunluklardan tümüyle uzak tutmaktır. Dış hakem ve tam biçimsel doğrulama açık. **(b)** Yeni bir adlı dış teorem gerekmiyor.

## 1. İlk yarı ve üç destek

Tam sayım ve önceki seçimli biçim ile gösterimi sabitleyelim. $T=\sum_p D_p$, $m=\lfloor n/2\rfloor$. Her satırda en başta sıfırdaki merkezin kendisi var. $A_p(m)$ artan uzaklıkla ilk $m$ yerde tam biten sınıf sayısıdır. $S_p$ yalnız pozitif tekil sayısı, $H_p$ her $h\ge4$ boylu sınıftan $\binom{h-2}2$ katkıların toplamıdır. Şu sonuçları kullanacağız.
$$
 \begin{split}
 W_p&=3A_p(m)-m+H_p+2S_p,\qquad W=\sum_p W_p,\\
 W&\le10T-4n^2+4n,\qquad K\ge(2n-1)/5,\\
 W_p&\ge3c-r.                                                       \tag{2}
 \end{split}
$$
Son satır ilk $m$ yerde **tam biten** herhangi $c$ pozitif sınıf ve bunların toplam $r$ üyesi için geçerlidir. Seçilmeyen tam sınıfların $3-h$ katkısını gerekirse $H_p$ sıfıra kadar getirir. Kesik kalan tek sınıf en çok iki birim götürür, sıfır sınıfı iki getirir. Boş seçimle $W_p\ge0$.

$C_0=2009/4960$. $n\le59$ için $(C_0-2/5)n\le3/10$ yeter. Şimdi $n\ge60$, $K<C=C_0 n-1/2$ varsayın. [Destek geometrisi §2](../paralel44/ISPAT.md) ile en küçük çevreleyen diskte iki temas çap veriyorsa sonuç doğrudan gelir. Aksi halde çevrel merkezi içinde taşıyan üç temas köşesi seçin. Üçgen dar açılıdır. Açılarını da aynı harflerle gösterip $X\ge Y\ge Z$ olsun. Her iki destek arasındaki üçüncüyü taşımayan sınır yolunda aynı yönde ilerleyince bir köşeden görülen uzaklıklar sıkı artar. Her destek yayı en az $n-2K$ kenar taşır.

Bir destek $P$ için karşı kenara yüksekliği $b_P$ olsun. $|Pq|<b_P$ verenler yakın, sadece tek bir desteğe yakın olanlar o desteğe özel. Her etiket en az bir desteğe yakındır. Karşı yaydan kimse $P$'ye yakın değildir. $h_P$ kendisi dahil yakın etiket sayısı ve $s_P=h_P-1$. Bunlar desteğe komşu iki yayda birer başlangıç aralığıdır.

**Katsayı değişince eşik denetimi.** Her $h=h_P$ için $h<9n/20\le m$. Gerçekten $b=n-h\ge2$, $u_0=C-(h-1)/2$. Dış karşılaştırmaların tek kotası §1 ile
$$
 (b-u_0)_+^2-(b-C)_+^2+(b-2u_0)_+^2-(b-2C)_+^2\le b(b-1)/2.
$$
Burada bütün yakın merkezlerin $D_q\le K$ olması kullanılır. Her birinin kendi ileri hedeflerinden kesin ayrılan dış uzunlukları tekrarlanmalı, bir dış hedef çiftinin orta dikmesi yakın merkezlerde ve aralarındaki açık kenarlarda birlikte en çok bir kez kesişebilir. $h\ge9n/20$ olsaydı $b\le11n/20$, $b\le2C$, $u_0\le893b/2728$, $b-C\le719b/2728+1/2$. Böylece sol eksi sağ en az
$$                \frac{4159}{1860496}b^2+\frac{645}{2728}b-\frac14>0 $$
olurdu. Önceki %40,5 varsayımı burada kullanılmadı.

## 2. İleri yönde kullanılacak üç alt sınır

$P$'nin iki kolunun yakın uzunlukları $a,b$ ve $s=a+b$ olsun. Kolların üstündeki konum numarası $i=1,2,\ldots$. Birinci kolda $i\le a$ iken $q_i$'den daha dıştaki $a-i$ hedef farklı uzaklıklarda ve yakın olmayan tüm hedeflerden kesinkes önce gelir. Nitekim ileri $y$ ve dış $z$ için $P,q_i,y,z$ sırasında $|Py|+|q_i z|>|Pz|+|q_i y|$ ve $|Py|<|Pz|$. Bu $a-i$ sınıf ilk $h_P$ içinde biter. $N_i$ bunlara giren karşı kol etiketi sayısı olsun. En fazla $i$ de geri hedef bulunur. Dolayısıyla (2) ile
$$                  W_{q_i}\ge 2a-3i-N_i.                           \tag{3}$$
Yalnız pozitif katkı alınır. Var olmayan bir konuma veya kolun yakın olmayan kısmına sıfır yazılır. $i>a$ için (3)'ün sağı $N_i=0$ ile zaten negatiftir. Her zaman $W_P\ge s/2$, çünkü $s$ yakın pozitif üye en az $s/2$ tam sınıf oluşturur.

Her iki kolda ilk $j$ konumun (3) katkılarının toplamı en az
$$                            js-2j^2-3j .                           \tag{4}$$
Bu karşı kol sayımının §2 sonucudur. Kısaca $s\ge2j$ iken $P$'ye en uzak $2j$ yakın etiketi işaretleyin. Karşı kolun $x$ etiketi ileri $y$'ye bağlanıyorsa $|Px|<|Py|$, bir $x,y$ çifti bütün iki kolda en çok bir kere bağlanabilir. Bu, aynı açık yayda en çok bir orta dikme tanığı bulunması ve kol değişince yarıçap sırasının ters dönmesinden gelir. İşaretli $x$'ler yalnız işaretli $y$'lere gidebildiği için en çok $j^2$ kullanım, kalanlar için en çok $j(s-2j)$ kullanım vardır. (3)'ü toplayıp bunları çıkarın. $s<2j$ ise (4) negatiftir.

Yalnız uzun kolda $a\ge b$ ve $\delta=a-b$ alalım. (3)'te $N_i\le b$ ile ilk $j$ yerden şu katkı gelir.
$$                     j(s+3\delta)/2-3j(j+1)/2 .                    \tag{5}$$

## 3. Ortak yarıçap ve ters uçta seçim

$X$'te iki kolun uzunluklarını $a,b$ ($a\ge b$), özel kısımlarını $v_1,v_2$, iki desteğe yakın kısımlarını $d_1,d_2$ yazın. Böylece
$$
 u=v_1+v_2,\quad d=d_1+d_2,\quad s=a+b=u+d,\quad \delta=a-b.
$$
Özel etiketler kolların başındadır. $X$ hariç bütün özel etiketlerin $X$'e uzaklıklarının en büyüğü $R$ olsun, hiç yoksa $R=0$. İki kolun **her ikisinde** uzaklığı $R$'yi geçmeyen bütün etiketleri, ayrıca $X$'i alıp $V$ oluşturun. İki kolda eklenen etiketler $e_1,e_2$, toplamları $e$. $u'=u+e$, $d'=d-e$, $v_i'=v_i+e_i$, $d_i'=d_i-e_i$. $|V|=u'+1$.

**Geometrik kontrol.** $R<b_X/3$ ve $R$, iki destek kirişinin her birinin dörtte birinden küçüktür. İlk sonuç [özel köşe hesabı](../paralel44/ISPAT.md) §4. İkincisi için bir özel köşenin kendi kolunun destek kirişine göre uzaklık oranı, [iki kol §1](../paralel45_sira/ISPAT.md) ile en çok
$$               \frac{\cos X}{\sqrt{1+\sin^2 X}+\sin X}.$$
İki destek kirişinin uzunluk oranı en fazla $\sin X/\sin(2X)=1/(2\cos X)$, çünkü $Y,Z\ge\pi-2X$ ve ikisi de dar. Böylece daha kısa kirişe göre bile oran en çok $1/(\sqrt7+\sqrt3)<1/4$. Bu hesap iki taraftan ayrı ayrı alınmış üst sınırları birbiriyle karıştırmadan aynı $R$'yi kullanmayı sağlıyor.

**Yerel aktarım.** $r_x=|Xx|$ yazın. $p,y$ farklı kollarda ve $V$ içinde, $z$ ise $y$'nin kolunda ondan ileride, iki destek arasında herhangi bir köşe olsun. Şu kural geçerlidir.
$$
 r_p\le r_y,\quad |py|=|pz|
 \quad\Longrightarrow\quad
 |yp|>r_y,\qquad |yp'|>|yp|\quad(p'\text{, }p\text{'den ileride}).    \tag{6}
$$
Burada $z,p'$ için $R$ koşulu aranmıyor. [İlk iki kol leması §2](../paralel45_sira/ISPAT.md) içindeki hesabı bu kapsamda yeniden verelim. $y$ kolunun uç desteği $Y_0$ yönünü sıfır alıp $X$'i orijin yapın. Gerekirse yansıtın. $Xy$ yönü $-\eta$, $Xp$ yönü $X+\beta$, $yz$ yönü $\gamma$ olsun. $0<\eta,\beta\le X$ ve $-\eta<\gamma\le\arg(yY_0)<15^\circ$. Son üst sınır, $yY_0$ yönünün $15^\circ$'den küçük olmasından gelir. Gerçekten $r_y<|XY_0|/4$, $X$'ten $yY_0$ doğrusuna uzaklık $\le r_y$ ve $\sin15^\circ>1/4$. Ayrıca $0<\eta+\gamma<90^\circ$ kap açısından gelir. $e_0$ birim $yz$ yönü ise
$$
 r_p\cos(X+\beta-\gamma)=p\cdot e_0
 =r_y\cos(\eta+\gamma)+|y-z|/2 .
$$
$X+\beta-\gamma$ ve $\eta+\gamma$ açıları $(0,\pi)$ içinde. İlk açının üst sınırı $X+\beta+\eta<\pi$ ile gelir. Böylece $\eta>X+\beta-2\gamma>30^\circ+\beta$ ve $\beta<30^\circ$. $X+\eta>90^\circ$ olduğundan $|yp|>r_y$.

Şimdi yansıtıp $p$ kolunun uç desteği $Z_0$ yönünü sıfır yapın. $Xp$ yönü $-\beta$, $Xy$ yönü $X+\eta$. $p p'$ yönü $\xi$ için $-\beta<\xi\le\arg(pZ_0)<15^\circ$. Birim $p p'$ vektörüne $w$ dersek $p\cdot w>r_p/\sqrt2$. $\xi\le0$ ise $y\cdot w<0$. $\xi>0$ ise $y\cdot w\le r_y\sin\xi\le r_y r_p/|XZ_0|<r_p/3$. Burada $pZ_0$ doğrusunun orijine uzaklığı $\le r_p$ kullanıldı. Böylece $(p-y)\cdot w>0$ ve ikinci iddia çıkar.

**Ayrı uzunlukları seçme.** $V$'deki her merkezden kendi kolunda geriye, $X$ dahil, bütün uzunlukları seçin. $X$'te $V$'ye görülen tüm farklı pozitif değerleri seçin. İki ayrı koldan her sırasız $p,y$ çifti için $r_p\le r_y$ olacak şekilde yön verin. Eşitlikte iki yönden biri seçilebilir.

* $y$'nin kolunda ondan ileride ve $X$'e yakın olan **hiçbir** $z$ için $|py|=|pz|$ yoksa $p$ satırında $y$'yi seçin. $|py|>r_p$ çünkü $\angle pXy>60^\circ$.
* Böyle bir $z$ varsa $y$ satırında $p$'yi seçin. (6) ile $|yp|>r_y$. Üstelik $p$'nin ilerisindeki hiçbir yakın hedef aynı değeri veremez.

Böylece seçilen her karşı etiket kendi kolunda o değerin **son yakın temsilcisidir**. Aynı satırda farklı karşı seçimler çakışamaz, çünkü biri ötekinin daha ilerisinde olurdu. Geri seçimlerle de çakışma yoktur. Bu, eşit yarıçaplı çiftlerde de geçerlidir. $X$ dışındaki geri seçimler ve karşı seçimler tam $\binom{u'+1}2$ ayrı kayıt verir. Desteğin kendi satırından en az $u'/2$ daha gelir.

**Dışarıdan kaç etiket bu sınıflara katılabilir?** Bütün seçilen uzunluklar en çok $2R<2b_X/3$. Yakın olmayanlar kesin daha uzaktır. $X$ satırında $V$ dışında aynı değerde etiket yok. $p\in V$'nin karşı kolundaki $V$ dışı her yakın etiketin yarıçapı $>R\ge r_p$. $X$ açısı nedeniyle bu etiket $p$'deki geri seçimlere giremez. Karşı seçimlere de giremez, çünkü onların son yakın temsilcisi seçildi. İşte bu nokta $z$'nin $R$ dışına çıkmasına izin vermeyi gerektiriyor. Yalnız aynı koldaki $d_i'$ dış etiket kalır.

Tüm seçilen sınıflar ilk $h_X$ içinde tamdır. (2) ile
$$
 \sum_{p\in V} W_p\ge
   3\left(\binom{u'+1}2+u'/2\right)-(u'+1)u'-\sum_i v_i'd_i'
      =\tfrac12u'^2+2u'-\sum_i v_i'd_i'.                           \tag{7}
$$

## 4. Aynı köşe için iki ödeme yapmama

$k=\lfloor25n/248\rfloor$ olsun. $Y$ ve $Z$'nin iki kolunda da ilk $k$ gerçek yakın yerde (3)'ün pozitif kısımlarını, desteklerde ayrıca kendi $s_P/2$ payını kullanın. $y=h_Y-1$, $z=h_Z-1$, $r$ hem $Y$ hem $Z$ yakın olanların sayısı. Böylece
$$                         u+y+z=n-3+r.                              \tag{8}$$

**$Y$ ile $Z$ çakışması.** İki isteğin büyüğünü tutun. C'nin §7 hesabındaki gibi, yayda $L$ kenar varsa ve iki taraf da aynı yere erişmişse $L\le2k$. Karşılıklı iki kolun uzunluğu $a_1,a_2\le L-1$. İsteklerin ikisi de pozitifse toplamları en çok $2(a_1+a_2)-3L\le L-4$. Küçüğü en çok $k$. Bir taraf sıfırsa kayıp yoktur. (4) ile bu iki desteğin toplamı en az
$$                k(y+z)-4k^2-6k+(y+z)/2-kr.                      \tag{9}$$

**Genişlemiş $X$ grubu.** (7) kullanılacaksa yalnız ek $e$ etiket önceki iki destekten talep alabilir. $X$'ten sayınca özel etiketlerin bitiminden sonraki $j$'nci ek nokta, karşı desteğin $b$ uzunluklu yakın kolunda o destekten $b+1-j$'nci yerdedir. Çünkü iki destekten de yakın olanların tümü iki başlangıç aralığının kesişimi, bu nokta o kesişimin $X$ tarafındaki ucundan $j$'ncidir. Bu yüzden kendi tarafında (3)'ten alınan miktar en çok
$$                 (2b-3(b+1-j))_+\le 2(j-1). $$
Buradaki $b$ **kol uzunluğudur**, yükseklik değildir. Bir kol için kayıp en çok $e_i(e_i-1)$. Bu bedeli (7)'den çıkarın.

$v_1'+v_2'=u'$, $d_1'+d_2'=d'$ ve $(v_1'-v_2')+(d_1'-d_2')=\delta$ olduğundan
$$                  \sum v_i'd_i'\le\frac{u'd'}2+\frac{\delta^2}8.$$
Bu, toplamları $\delta$ olan iki gerçel sayının çarpımının $\delta^2/4$'ü geçmemesidir. Ayrıca $\sum e_i(e_i-1)\le e^2$. Net ek katkı bu nedenle en az
$$
 \frac{u^2}2-\frac{ud}2-\frac{\delta^2}8+2u'+\frac{3u-d}{2}e .         \tag{10}
$$
Bu biçim için $d\le u$ durumunu kullanacağız.

## 5. Üç ayrı durum

Her durumda (9)'a eklenebilen $X$ katkısı en az
$$
                 ku-\frac{24}{25}k^2-\frac{27}{13}k+\frac u2-\frac12 .        \tag{11}
$$
İlk iki durumda destek $X$ kendi $s/2\ge u/2$ payını ayrıca verir. (4) ve (5)'te gerçel $j$ kullanmak için komşu iki tamsayıyı ortalaması $j$ olacak şekilde karıştırın. Varyans en çok $1/4$. İki durumda da en büyük konum $\lceil4k/5\rceil$. Karşı uçta kullanılan $k$ ile toplamı en çok $9k/5+1<n-2K$ olduğundan (9) ile hiçbir örtüşme olamaz. Burada $9\cdot25/(5\cdot248)<1-2C_0$.

1. **$d\ge4u/9$.** $s\ge13u/9$ ile (4)'te $j=9k/13$ seçin. Doğrusal ana terim en az $ku$, kare kaybı $162k^2/169\le24k^2/25$ ve $3j=27k/13$. Yuvarlamayla en çok $1/2$ daha gider.
2. **$d+3\delta\ge3u/2$.** $s+3\delta\ge5u/2$ ile yalnız uzun kolda (5)'te $j=4k/5$ seçin. Doğrusal ana terim en az $ku$, kare kaybı $24k^2/25$, diğer kayıp $6k/5$ ve yuvarlama bedeli en çok $3/8$.
3. **İki önceki eşik de sağlanmıyor.** $u>0$, $\tau=d/u\le4/9$ ve $\delta/u\le1/2-\tau/3$. (10)'da $d\le u$ nedeniyle son terim negatif olamaz. İlk üç terim en az
$$
 u^2\left(\frac12-\frac\tau2-\frac{(1/2-\tau/3)^2}{8}\right)
 \ge \frac{6119}{23328}u^2\ge\frac{25}{96}u^2
 \ge ku-\frac{24}{25}k^2.
$$
Parantez verilen aralıkta azalır. Son adım kare tamamlamadır. $2u'\ge u/2$ kalan terimlere yeter. Bu durumda $X$'te ileri sayım ayrıca eklenmez.

## 6. Son aritmetik

(8), (9) ve (11) birlikte
$$ W\ge kn-\frac{124}{25}k^2-\frac{144}{13}k+n/2-2.$$
Parabolün tepesi $25n/248$'dir. Aşağı yuvarlama hatası birden küçük olduğundan
$$
 W\ge\frac{25}{496}n^2- n
   +\left(\frac32-\frac{144\cdot25}{13\cdot248}\right)n
     -2-\frac{124}{25}
 \ge\frac{25}{496}n^2-n.
$$
Son adım $n\ge60$ için geçerli. (2) ile
$$
 K\ge T/n\ge\left(\frac25+\frac{25}{4960}\right)n-\frac12
             =\frac{2009}{4960}n-\frac12.
$$
Bu, başlangıç varsayımına aykırıdır. İspat $K$ küçük varsayımını kullandığından tüm çokgenler için iddia yalnız bir köşenin varlığıdır. $K$ tamsayı olduğundan (1) çıkar. $\square$

## 7. Denetim

**(d)** İlk yöntem ve ikinci yöntem, dış eşik ve genişletilmiş küme birleştirmesini simgesel hesap, tamsayı açılımı ve kalan sınıflarıyla karşılaştırıyor. İç okuma, Lean kapsamı ve tam çıktı ayrıca kaydedildi. Sonlu geometrik sınama, yenilik olan dış eşe dikkat edilmesi için özel olarak seçildi.

$(x,y)$ gösterimi $x+\mathrm i\sqrt3 y$ olsun. $X=0$, $Y=1$, $Z=(1/2,1/2)$, $r=19/100$, $G(a)=((1-3a^2)/(1+3a^2),2a/(1+3a^2))$. Alın
$$ y=(r/2,-r/2)G(1/20),\qquad p=(kr/2,kr/2)G(1/1000).$$
$w=(1,43/500)$ ile $z=y+2w((p-y)\cdot w)/(w\cdot w)$ olsun. $k$ için $1,99/100,49/50,19/20$ denenir. Çevre sırası $X,y,z,Y$, ardından $i=1,\ldots,t-1$ için
$$ (1-i/(2t),\ i/(2t)+i(t-i)/1000),$$
ardından $Z,p$ alınır. $t=3,4,5$. Bu örneklerde $y$ özel, $p$ özel değil ama $V$'ye giriyor. $z$ ise $V$ dışında ve $|py|=|pz|$. Bu yüzden $p,y$ çifti için $y$ satırının seçilmesi gerçekten gerekiyor. Örnekler §3'ün yerel testleridir ve başlangıçtaki küçük $K$ varsayımına dayanmıyor.

**(c) Kapsam.** Bu, %42'yi aşmıyor. Çekirdek geçişlerinin ayrı sayımı bu katsayının öncülü değildir. Bu sayımın sağladığı ek kısıtları her küçük $K$ durumunda daha güçlü bir sonuca dönüştürme adımı açık.

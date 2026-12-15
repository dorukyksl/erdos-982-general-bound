# İki ayrı yarıçap kesimiyle her n için 4141/10000

15 Aralık 2026 · Doruk Yüksel · Yapay zekâ destekli yerel araştırma, tur 57

**(a,c,d) Yazılı teorem adayı.** Sıkı dışbükey düzlem konumundaki $n\ge3$ noktada $K$ bir köşeden öbürlerine görülebilen en büyük farklı pozitif Öklid uzaklığı sayısıdır. İddia
$$
             \boxed{ K\ge\left\lceil\frac{4141}{10000}n-\frac12\right\rceil. }
$$
Buradaki $0.4141$ ve diğer sonlu ondalıklar tam kesirlerdir. Geometrik kısım temel düzlem geometrisiyle kuruluyor. Son adımda gerçek değişkenlerin bütün bölgesi sonlu bir rasyonel işaret belgesiyle örtülüyor. **(b)** Büyük boyut taslaklarından veya başka bir açık iddiadan öncül alınmıyor. Tam biçimsel doğrulama ve bağımsız dış hakem incelemesi henüz yoktur.

## 1. Geometrik model ve iki durumun eksiksizliği

$c=0.4141$, $\nu=1/n$. Tersini varsayın, $K<cn-1/2$. Üçgen doğrudan, $4\le n\le35$ iken [komşu sıra sayımı, (2)](../paralel42_uclu/ISPAT.md) ile $K\ge 2n/5$ yeter. Dolayısıyla $n\ge36$ ve bundan sonra da $K\ge2n/5$ kullanılır.

[Destek geometrisi §2](../paralel44/ISPAT.md) uyarınca en küçük çevreleyen diskin merkezi çembere değen etiketlerin dışbükey zarfındadır. Bir çapın iki ucu varsa bu uçlardan birinden uzun sınır yolu boyunca en az $n/2$ sıkı artan uzaklık elde edilir. Yoksa temasların dışbükey zarfını üçgenleyin. Çevrel merkez bir köşegende olamayacağı için onu içinde tutan bir temas üçgeni bulunur ve dar açılıdır. Ancak bu seçimden sonra açıları büyükten küçüğe $X,Y,Z$ diye adlandırıyoruz. Belirli bir etiketin en büyük açı olması gerekmiyor.

$P,R,S$ üç desteğin herhangi bir sıralanışı olsun. $PR$ yayı üçüncü desteği taşımayan sınır yoludur. Bu yayda her ara köşenin $P,R$'ye bakış açısı en az $\pi-S>90^\circ$ ve yayda seçilen üçlülerde orta açı en az bu kadar büyüktür. Dolayısıyla her merkezde tek yönde ilerledikçe uzaklıklar sıkı artar. $b_P$ üçgende $P$ yüksekliği. $|Pq|<b_P$ ise $q$ bu desteğe yakın, aksi halde dış hedef. Yalnız bir desteğe yakın olana o desteğin özel köşesi denecek. Her ara etiket bulunduğu yayın uçlarından en az birine yakındır. Nitekim
$$
 |Pq|^2+|Rq|^2<|PR|^2<b_P^2+b_R^2.
$$
Son eşitsizlik $\sin^2P+\sin^2R=1+\cos S\cos(P-R)>1$'den gelir. Karşı desteğe uzaklık en az onun yüksekliğidir. Yakın etiketler destekte başlayan iki kol oluşturur, özel etiketler her kolun ilk parçasıdır. Desteğin kendisi de özeldir.

**Kısa durum.** $YZ$ yayındaki bütün $Y$-özel köşeler $Y$'ye $b_Y/2$'den kesin yakınsa [tek kol ispatı §§1–3](../paralel57h/KORUMA.md) daha kuvvetli $K\ge\lceil0.414882n-1/2\rceil$ veriyor. Özel ara etiket yoksa koşul boşuna sağlanır.

**Uzun durum.** Geriye $YZ$ üzerinde bir $Y$-özel $q$ için $|Yq|\ge b_Y/2$ kalır. Eşitlik buraya dahildir. [Açı hesabı §§2–3](../paralel57g/ACI.md) ile her $X$-özel köşe $p$ için
$$
                  |Xp|<0.09b_X .                                      \tag{1}
$$
Kısaca $\alpha=\sin Y\cos X/\sin Z$ alınınca kosinüs teoremi $4\alpha^2+9\alpha-3\le0$ ve $0<\alpha<0.295$ verir. $r=|Xp|/b_X$ için $r^2+2(1-\alpha)r\le2\alpha^2/(1+\alpha)$ olduğundan (1) çıkar. Bundan sonra yalnız bu durumda çalışıyoruz.

## 2. Dış hedef çiftlerinin tek kullanımı

Her destek için, kendisi dahil yakın etiket sayısı $h_P=1+t_1+t_2$ ve $H_P=h_P/n$ olsun. $t_i$ iki koldaki yakın boylarıdır. Dış hedef sayısı $b=n-h_P$. Dış hedeflere giden ayrı uzaklık sayısını bir merkez $q$ için $a_q$ yazın. Bir kolun $i$'inci yakın merkezinden kendi kolundaki $t_j-i$ ileri yakın uzaklığın tamamı farklıdır ve hepsi dış uzaklıklardan kısadır. Gerçekten $P,q,y,z$ çevre sırasında ileri yakın $y$ ve dış $z$ için
$$
             |Py|+|qz|>|Pz|+|qy|
$$
kesişen köşegenlerden gelir. Bu yüzden $a_q\le K-(t_j-i)$, ayrıca $a_P\le K-\max(t_1,t_2)$.

[55b §§2–3](../paralel55b/DIS.md) ve [56b §1](../paralel56b/DIS.md) hesabını özetleyelim. Her dış hedef çifti için orta dikme, iki hedef arasındaki **yakınları taşıyan açık yayda** tek kez sınırı keser. Noktaların doğrunun karşılıklı açık yanlarında olması ve dışbükeylik bunu sağlar. Olay bir merkezde eşuzaklık veya açık kenarda sıranın değişmesidir. Aynı çift için o yolda iki ödeme alınamaz.

* Bir yakın merkezde, her $r$ üyeli dış sınıftan $\binom r2$ eşuzak çift çıkar. Toplam en az $(b-a_q)_++(b-2a_q)_+$, burada $x_+=\max(x,0)$.
* İki ardışık yakın merkezde en az $(b+1-a_p-a_q)_+$ açık kenar tersliği vardır. İki uzaklık sırasının numara ikilileri farklıdır, çünkü hedefler kenarın aynı yanındadır. Her terslikten bir hedef silince kalanlar iki koordinatta da sıralı ve koordinat toplamları farklıdır.
* Dışları sırayla $x_1,\ldots,x_b$ yazın. $x_i$'de yalnız ileri dışları ve yalnız geri dışları ayrı saymak aynı yaydan $(b-i-K)_++(i-1-K)_+$ çift daha zorlar. Merkez dışarıda olduğundan önceki ikisiyle kesişmez. $s=(b-K)_+$ ile toplam $s(s-1)$'dir.

$H=H_P$, $\delta=(t_1-t_2)/n$ ve
$$ B(H)=(1-c-H/2)^2+(1-2c)^2-(1-H)^2/2 .$$
$b<2K$ olduğunda [56b (2)–(3)](../paralel56b/DIS.md) ile
$$
        0\ge B(H)+(1-H)\nu/2+3\delta^2/4 .                           \tag{2}
$$
İlk kareler tam kalır, çünkü $b-K+t_i=n-1-K-t_{3-i}>0$. Kolları ayrı tutan hesap, $\frac12\sum_i[(b-K+t_i)_+^2+(b-2K+2t_i)_+^2]\le b(b-1)/2$ biçimindedir. Her kolda kesilmiş doğrusal fonksiyonların uç ortalamaları integralden küçük değildir. Birinci seviyede dış merkezler $-s^2+s$ terimini tam götürür. $|\delta|<1-2c$ ise $3/4$ yerine $5/4$ geçerlidir. Ayrıca bir kolda ilk $v$ konumun her birinde o konumun geriye doğru bütün uzunlukları dışlardan kısa ise $b>K$ iken (2)'ye $(v-t_i/2)_+^2/n^2$ eklenir. Bu, o kolda $i$ ve $t_i$ indislerinin karışmaması için açıkça $\sum_{j=1}^v(2j-t_i)_+\ge(v-t_i/2)_+^2$ demektir.

$x=0.40738$, $u_0=1-2x=0.18524$. Her destekte
$$
                  H_P<x-1.4\nu .                                      \tag{3}
$$
$H_P\le0.2$ ise doğrudan. Daha büyükse $b<2K$. $B(x)=4919/10^{10}>0$, $B'(H)=c-H/2$ ve $H<(2cn)/n=2c$ olduğundan (2) ile $H<x$. $\Delta=x-H$ yazın. $(c-x/2+\Delta/4)\Delta>(1-x+\Delta)\nu/2$. Buradan (3) gelir, çünkü $(1-x)/2>1.4(c-x/2)$ ve $1/2>1.4/4$.

## 3. Dört değişkene indirgeme ve iki destek arasındaki bağ

Artık $h=h_X$, $H=h/n$. Kollar $XY,XZ$ sırasındadır. $U$ harfi bu bölümden itibaren bir **oran**. $X$-özel etiket sayısı $u=1+v_1+v_2$, $U=u/n$. Yarıçapı $b_X/3$'ten kesin küçük olanlar $V$ olsun, $w=|V|=1+w_1+w_2$, $W=w/n$. (1) ile $v_i\le w_i\le t_i$. $\ell_i=t_i-w_i$. Birinci kolun sondaki $\ell_1$ yakın hedefi arasında $|Yy|<b_Y/2$ sağlayanların sayısını $s$ yazın. Dört gerçel değişken şunlar.
$$
 e=W-U,\qquad l=(\ell_1+\ell_2)/n,\qquad
 t=|\ell_1-\ell_2|/n,\qquad q=(\ell_1-\ell_2-s)_+/n.
$$
$H=U+e+l$. Her köşe en az bir desteğe yakın olduğundan $U\ge1-H_Y-H_Z$. (3) ile
$$
       e\ge0,\quad 0\le q\le t\le l,\quad e+l\le x-u_0=:D=0.22214.   \tag{4}
$$
$X,Y$'ye çift yakın olanların sayısı $d_1=t_1-v_1$. Şu sayı, $Y$'nin $X$ yönündeki geriye korumasında kaybolabilecek oranı sınırlar.
$$
             \theta=(d_1-s)/n\le e+(l-t)/2+q.
$$
Gerçekten $d_1-s=w_1-v_1+\ell_1-s$ ve $\ell_1-s\le\min(\ell_1,\ell_2)+nq$.

**Desteklerin ortak alt sınırı.** $R=x/4-e-(l-t)/2-q$, $k=3.45$. O zaman
$$
                    U>u_0+kR_+^2+1.95\nu .                            \tag{5}
$$
$Y$'nin $YX$ kolu uzunluğu yakınlar için $T$ olsun. İlk $T-d_1$ hedef $Y$-özeldir. Bunlar [56b §3](../paralel56b/DIS.md) ile $b_Y/2$ içinde. $s$ adet çift yakın da aynı koşulu sağlar. Kendi kolundaki artışla bu yarıçapın içinde en az ilk $T-n\theta$ konum vardır. Bu satırlarda geriye bütün uzunluklar, üçgen eşitsizliğiyle dış uzunluklardan kısadır.

$\Delta=x-H_Y$. $\Delta\ge0.052$ ise $R_+\le x/4$ ve $0.052>k(x/4)^2+0.55/36$. Öbür durumda $H_Y>0.35$ ve $K<n-h_Y<2K$, dolayısıyla (2) kullanılabilir. $\delta$ farkında $YX$ ilk kol olsun. $3\delta^2/4+(A+\delta/4)_+^2\ge(12/13)A_+^2$ kare tamamlama ile çıkar. $A=(H_Y-\nu)/4-\theta$ alınca
$$
 (c-x/2+\Delta/4)\Delta>
     (1-x+\Delta)\nu/2+\frac{12}{13}\big(R-(\Delta+\nu)/4\big)_+^2 .
$$
$\eta=(\Delta+\nu)/4\le x/4$ için
$(R-\eta)_+^2\ge R_+^2-(x/2)\eta+\eta^2$.
$R\ge\eta$ ise açıp $R\le x/4$ kullanın, aksi halde sağ taraf en çok $2\eta^2-(x/2)\eta\le0$. Şimdi $g=12/13$ ve
$$
       J=c-x/2+gx/8+(1/4-g/16)\cdot0.052 .
$$
Yerine koyup negatif kayıp oluşturmayan terimleri atınca $J\Delta>gR_+^2+[(1-x)/2-gx/8]\nu$. $g>kJ$ ve $(1-x)/2-gx/8>0.55J$. İki durumda da $\Delta>kR_+^2+0.55\nu$. $Z$ için (3) eklenince (5) çıkar. Bu işlem iki desteğin aynı hedef çifti üzerindeki olaylarını toplamıyor.

## 4. İki farklı başlangıç parçası için ayrı ücretler

Her iki blok $U$'nun temsil ettiği özel küme ve $V$ için şu olgu geçerlidir. Kendi kolunda $X$ dahil geriye tüm kirişleri büyük yarıçaplı uca, iki kol arasındaki her kirişi iki ucundan birine yazıp her satırda birbirinden farklı, dışlarda görünmeyen uzaklıklar elde edebiliriz. [Bağımsız doğrudan yönlendirme ispatı](../paralel57j/HAKEM.md) ile [orman üzerinden ispat](../paralel57i/KESIM.md) bu kapsamı verir. Burada $V$ için $|Xp|<|XY|/4$ varsayımı yapılmaz. $V$ içindeki her kiriş $2b_X/3$'ten kısa ve bir $V$ köşesinden dışa giden her kiriş bundan uzundur.

Boyu $m=1+a_1+a_2$ olan böyle bir bloğun merkezlerinde dışlarda görünmeyen farklı uzunlukların toplamı $L_m$ olsun. Geri ve karşı kirişlerden $\binom m2$, $X$'in kendi satırından $(h-1)/2$ elde ederiz. Birinci ve ikinci kolda başlangıçtaki her satır için bu kayıtlarla çakışmayan, dışlardan da ayrı $m_1,m_2$ ek uzunluk olsun. Her kolda ilk $k_i\le a_i$ satırda kayıtları kaldırıp yalnız ileri yakınları alın. Kaldırılan karşı kirişlerin sayısı en çok $k_1a_2+k_2a_1-k_1k_2$. Böylece
$$
 \begin{aligned}
 L_m\ge{}& (m^2+h-m-1)/2+a_1m_1+a_2m_2\\
   &+ k_1(t_1-m_1-a_2-k_1-1)+k_2(t_2-m_2-a_1-k_2-1)+k_1k_2 .          \tag{6}
 \end{aligned}
$$

**Özel küme.** [İki kesim §2](../paralel57i/KESIM.md) ile
$$
                 m_1=\ell_1,\qquad m_2=\ell_2+nq .
$$
Kendi kollarındaki $\ell_i$ ileri uzunluklar $b_X/3-0.09b_X$'ten büyük, oysa özelden özele değerler $0.18b_X$'ten küçüktür. İkinci kolda alternatif olarak ilk koldaki $\ell_1-s$ hedefi kullanılır. Bunlar (1)'deki gerçek en büyük özel yarıçap oranı $\sigma$ için $b_X/3\le |Xy|<(1-2\sigma)b_X$ sağlar. İkinci koldaki özel merkezden bu hedeflere uzaklıklar dıştan kısa, özel içlerinden uzun ve birbirinden farklıdır. Karşı kolun katkısıyla kendi ileri uzunlukları **toplanmaz**, büyükleri alınır.

$\Delta_v=|v_1-v_2|$ olsun. Uzun özel kolda $k_i=\lfloor\Delta_v/2\rfloor$, diğerinde sıfır seçin. $k_i(\Delta_v-k_i-1)\ge\Delta_v^2/4-\Delta_v/2$. $v_2\ge v_1$ ise ek $nq$ uzunluğundan $v_2-k_2\ge(u-1)/2$ satırda yararlanılır. $v_1>v_2$ ise
$v_1\ell_1+v_2(\ell_2+nq)\ge(u-1)n(l+q)/2-\Delta_v nt/2$, çünkü $|\ell_1-\ell_2-nq|\le nt$. İlk durumda aynı alt sınır, kesimle kaybolan $k_2nq$ çıkarıldıktan sonra geçerlidir. Böylece kare tamamlamak
$$
 L_u\ge (u^2+h-u-1)/2+(u-1)n(l+q)/2-(nt+1)^2/4                         \tag{7}
$$
verir.

**Büyük blok.** Bu tahmini yalnız $l\le u_0+e$ ise istiyoruz. (5) ile $l<W$, yani $\ell=\ell_1+\ell_2<w$. (6)'da $m=w$, $m_1=m_2=0$, $r=\lfloor(\ell-1)_+/2\rfloor$, $k_i=\min(r,w_i)$ alın. İki kol birden kısalamaz çünkü $2r\le w-1$. İkisi de yeterliyse artış $r(\ell-r-2)\ge\ell^2/4-\ell$. Örneğin birinci kolda $w_1<r$ ise kayıp $(r-w_1)(\ell_1-w_2-1)$. Pozitifse çarpanların toplamı $r+\ell_1-w\le3\ell/2-w$. Öteki kol simetrik. Sonuçta
$$
 L_w\ge(w^2+h-w-1)/2+\ell^2/4-\ell
                      - n^2(1.5l-u_0-e)_+^2/4 .                         \tag{8}
$$

## 5. Kalan üç zorunlu eşitsizlik

$X$'in dış hedef sayısı $b=n-h>K$. Yukarıdaki $m$ boylu herhangi bir blok için kalan iki kolda $j_1,j_2$ yakın konum, $j_1+j_2=h-m$ olsun. (2)'yi kuran aynı olay sayımında blok içindeki $m$ satırda $2b-3a_p$ alt sınırını, $m-1$ iç kenarda $b+1-a_p-a_{p'}$ alt sınırını kullanın. Blok uçlarında $a_p\ge1$ ve $\sum a_p\le mK-L_m$. Kalan konumlarda yalnız ilk eşuzaklık düzeyini ve dışlarda kendi paylarını alın. [55b §5](../paralel55b/DIS.md) gibi
$$
\begin{aligned}
 \binom b2\ \ge{}&3mb-5m(cn-1/2)+5L_m-b+m+1\\
 &+(h-m)(b-cn)+[(h-m)^2+(j_1-j_2)^2]/4+(b-cn)^2-1/4 .                 \tag{9}
\end{aligned}
$$
Burada $X$ için $b<2K$ gerekmiyor. $m=u$ ve $m=w$ ile iki **ayrı** uygulama yapacağız. Bunları aynı ödeme bütçesine eklemiyoruz.

$a=2-3c$, $b_0=c^2-2c+1/2$. $L_m=(m^2+h-m-1)/2+G$ alt sınırını yazıp (9)'un sağından solunu çıkarınca, $S=m/n$, $d=H-S$ ile
$$
 n^2[b_0+aS+(c-3S)d-d^2/4]+(j_1-j_2)^2/4+
 n(4S+3d-1/2)-7/4+5G\le0 .                                           \tag{10}
$$
Şimdi $U_*=u_0+kR_+^2$, $k=3.45$ olarak tanımlayın.

* $m=w$ halinde $S=U+e$, $d=l$, $|j_1-j_2|=nt$. (8) kullanılır. $U$ katsayısı $a-3l>0$. $U$ yerine (5)'teki $U_*+1.95\nu$ koyunca kalan doğrusal ve sabit terimler en az
$$
       n[4u_0-1/2-x+1.95(a-3x/2)]-7/4>0 ,
$$
çünkü $l<W$ ve $l+W=H<x$. Bu hesap yalnız $l\le u_0+e$ şartında kullanılacak.
* $m=u$ halinde $S=U$, $d=e+l$. $(j_1-j_2)^2/4$'ü atıp (7)'yi kullanın. $U$ katsayısı $a-3e-l/2+5q/2\ge a-3D>0$. (5)'ten sonra doğrusal ve sabit kalan en az
$$
 n[4u_0-1/2+1.95 a-3.5D]-3>0 .
$$
Gerçekten kalan katsayı $4U+3e+l/2-1/2-5(t+q)/2+1.95(a-3e-l/2+5q/2)$. $t\le l$, $q\ge0$ ve $e+l\le D$ yeterlidir.

Dolayısıyla aşağıdaki eşitsizlikler gereklidir.
$$
\begin{aligned}
 A={}&b_0+(a-3l)(U_*+e)+cl+l^2+t^2/4
       -5(1.5l-u_0-e)_+^2/4\le0 \quad (l\le u_0+e \text{ ise}),\\
 B={}&b_0+c(e+l)-(e+l)^2/4+(a-3e-l/2+5q/2)U_*-5t^2/4\le0,\\
 C={}& U_*+e+l-x\le0 .                                                \tag{11}
\end{aligned}
$$
Sonuncusu (3) ve (5)'tendir.

## 6. Bütün gerçek bölge için sonlu işaret belgesi

(4) tam olarak şu beş köşenin dışbükey zarfıdır.
$$
 (0,0,0,0),\quad (D,0,0,0),\quad (0,D,0,0),\quad (0,D,D,0),\quad (0,D,D,D).
$$
Ağırlıkları sırasıyla $1-(e+l)/D,e/D,(l-t)/D,(t-q)/D,q/D$ alın. [Belge](agac.json) bu simpleksi ikili bölüyor. Dört girişli $[i,j,L,R]$ düğümünde sıfırdan başlayan $i,j$ köşelerinin orta noktasını birinci çocukta $i$ yerine, ikincide $j$ yerine koyun. İki alt simpleks, ebeveynin $\lambda_i\le\lambda_j$ ve $\lambda_i\ge\lambda_j$ kısımlarıdır. Eşitlik içerilir, açıkta nokta kalmaz.

Yaprak üç negatif olmayan tamsayıdır. Toplamları pozitif, oranları $\alpha,\beta,\gamma$. $\alpha>0$ ise yaprağın her köşesinde $l\le u_0+e$ doğrulanır. Doğrusallıkla bu koşul bütün yaprakta geçerlidir. Bu yüzden (11) doğru olsaydı $\alpha A+\beta B+\gamma C\le0$ gerekirdi.

Bir yaprağın yerel ağırlıklarını $\lambda_i$ yazın. Köşelerde $R_i=R(v_i)$ ve $J_i=1.5l_i-u_0-e_i$ olsun. $P=\sum_i\lambda_i(R_i)_+$, $Q=\sum_i\lambda_i(J_i)_+$ tanımlayın. Her noktada
$$
       R_+^2\ge 2RP-P^2,\qquad (1.5l-u_0-e)_+^2\le Q^2.
$$
İlki $P\ge0$ ve kare tamamlamadan, ikincisi pozitif parçanın dışbükeyliğinden. $a-3l$, $a-3e-l/2+5q/2$ ve 1 pozitiftir. Böylece (11)'de bu iki yer değiştirme toplamı **alttan** sınırlar. Sonuç en çok üçüncü dereceden bir polinomdur. Derecesi eksik her terimi $(\sum_i\lambda_i)$'nin uygun kuvvetiyle çarparak homojen kübik $G$ oluşturun. Ağırlıklar toplamı 1 olduğundan değer değişmez.

**(d)** [Birinci denetleyici](kutup.py) bu kübiğin simetrik üç doğrusal formunu doğrudan kuruyor. [İkinci denetleyici](fark.py) $H,S$ cinsinden açılmamış ifadeyi tamsayı ölçeğinde değerlendiriyor. Birim koordinat vektörleri $i,j,k$ sembolleriyle gösterilirse ikinci yöntem her simetrik katsayıyı
$$
 \frac{G(i+j+k)-G(i+j)-G(i+k)-G(j+k)+G(i)+G(j)+G(k)}{6}
$$
ile hesaplıyor. Tekrarlanan indisler de dahildir. İki yöntem bütün katsayıları sıra sıra karşılaştırır.

202 yaprağın her birinde $\binom73=35$ tane $i\le j\le k$ katsayısı vardır. 7.070 kesin kesrin tamamı pozitif, en küçüğü
$$
                  1112757399687/80000000000000000 .
$$
Böylece $G$ pozitif, çünkü sıralı tüm üçlüler için $\lambda_i\lambda_j\lambda_k\ge0$ ve toplamları 1. Bu her yaprakta (11) ile çelişir. Sonlu belge gerçek koordinatları yaklaşık noktalara indirgemiyor. §1'deki kısa durumla birlikte ispat tamamlanır. $\square$

**(c)** Geometri, komşu sıraları, seçilen iki kesimin modele geçirilmesi ve doğrulama programları incelemeye açıktır. $0.4141$ sonucu $0.42$ veya genel yarı sonucunu vermez. [Çalıştırma](tekrar.py) · [Kayıt](denetim.log) · [Biçimsel kapsam](LEAN.md)

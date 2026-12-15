> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# İkinci desteğin geri uzaklıkları ile genel %41,155

15 Aralık 2026 · B kolu · Yazılı ispat adayı

**(a,c)** Düzlemde sıkı dışbükey konumdaki $n\ge3$ nokta için $K$, bir köşeden görülen farklı pozitif Öklid uzaklıklarının en büyüğü olsun. İddia
$$
              \boxed{K\ge\left\lceil 0.41155n-\tfrac12\right\rceil}.                 \tag{1}
$$
Bütün sonlu ondalıklar tam kesirlerdir. **(b)** İlave adlı bir teorem varsaymadık. Önceki [dış hedefler hesabının](../paralel55b/DIS.md) aynı hakkı iki yerde kullanmama gerekçesi ve [iki kol seçimi](../paralel45_sira/ISPAT.md) kullanılıyor. Asimetri bedelini saklama fikri C kolunda da var. Burada ikinci büyük açının ilk kola verdiği yeni geometrik kısıtı birinci büyük açının iki kol sayısına taşıyoruz. İki desteğin aynı çifte ait hakları toplanmıyor.

## 1. Ortak gösterim ve dış hedefler hesabı

$n=3$ doğrudan, $4\le n\le43$ için [komşu sıraları](../paralel42_uclu/ISPAT.md) ile $K\ge2n/5$ yeter. $n\ge44$ ve
$$
       2n/5\le K< cn-1/2=C,\qquad c=0.41155
$$
varsayalım. [Destek geometrisi §2](../paralel44/ISPAT.md) ile en küçük çevreleyen diskte karşılıklı temas çifti varsa bir uçtan yarı sonucu vardır. Yoksa diskin merkezini içinde taşıyan üç temas seçilebilir. Açılar dar, adları $X\ge Y\ge Z$ olsun. Bir destekte $P$ yüksekliği $b_P$ ise $|Pq|<b_P$ olan köşeleri yakın sayıyoruz. Her köşe en az bir desteğe yakın. Her ara köşe yalnız üzerinde bulunduğu yayın uçlarına yakın olabilir. Bir destek yalnız kendisine yakın. Destekler arasındaki üçüncüyü içermeyen yayda her merkezden aynı yöndeki uzaklıklar sıkı artar.

Bir destekte $h$ yakın, $b=n-h$ dış hedef var. İki kolda kendisi hariç yakın sayıları $t_1,t_2$, dolayısıyla $h=1+t_1+t_2$. Dış hedeflere giden farklı uzaklıkların sayısını $a_p$ yazın. Bir kolda destekten $i$ kenar sonraki yakın merkez $q_i$ ve o kolun yakın sayısı $t$ için
$$
       a_{q_i}\le K-(t-i),\qquad a_P\le K-\max(t_1,t_2).
$$
İleri yakın hedef $y$ ve dış hedef $z$ için sıralı dört köşede kesişen köşegenleri kullanınca $|Py|+|q_i z|>|Pz|+|q_i y|$. Böylece ileri yakınlara giden $t-i$ uzunluğun her biri bütün dış uzunluklardan kısadır.

**Dış haklar.** Bir sırasız dış hedef çiftinin orta dikmesi yakınları taşıyan açık yayda tam bir kez keser. Bu kesişim ya eşuzak merkez ya da açık kenardaki sıkı sıra değişimidir. Dış hedefleri çevre sırasında $x_1,\ldots,x_b$ yazın. Dış merkezin kendi sırasından da aynı yöndeki ileri ve geri dış hedefler için ayrı ayrı en az $(b-l-K)_+,(l-1-K)_+$ eşuzak çift çıkar. Burada merkez $x_l$, $r_+=\max(r,0)$. İki hedef indisi de $l$'den büyük veya ikisi de küçük, bu yüzden kullanılan hak tam yakınlarınkiyle aynı açıktaki yayda. Yakın merkezlerden ve aralarındaki açık kenarlardan ayrı en az $s_b(s_b-1)$ hak, $s_b=(b-K)_+$.

Bir yakın merkezde iki düzeyde en az $(b-a_p)_++(b-2a_p)_+$ eşuzak çift var. Bir dış sınıfın $r$ üyesinden $\binom r2\ge(r-1)_++(r-2)_+$ gelir. Ardışık yakın merkezlerde de en az $(b+1-a_p-a_q)_+$ sıkı dış terslik var. Gerçekten iki merkeze göre sıra ikilileri farklıdır, çünkü bir kenarın aynı açık tarafındaki iki nokta iki çembere birlikte ait olamaz. Her terslikten bir hedef atılınca kalan zincir en çok $a_p+a_q-1$ üyeli.

$b<2K$ halinde [55b §§2–3](../paralel55b/DIS.md) toplamını kol asimetrisini silmeden yazalım. $f_\ell(i)=(b-\ell(K-t+i))_+$, $\ell=1,2$ için bir kolda merkezin yarım payı ve her konumun tam payı en az $\int_0^t f_\ell+f_\ell(t)/2$. Açık kenarların katkısı da en az $\sum_{i=1}^t f_2(i-1)\ge\int_0^t f_2$. İki kolda birinci düzeydeki $-s_b^2+s_b$ dış merkezlerle yok olur. Dolayısıyla
$$
 \frac12\sum_{j=1}^2\left[(b-K+t_j)_+^2+(b-2K+2t_j)_+^2\right]\le\binom b2. \tag{2}
$$
İlk düzeyde herhangi bir merkez için $t-i$ yerine daha büyük sayıda, dışlarda bulunmayan ayrı uzunluk elde edilirse ve $b>K$ ise farkın tamamını (2)'nin soluna ekleyebiliriz.

$H=h/n$, $\delta=(t_1-t_2)/n$ ve
$$
 B(H)=(1-c-H/2)^2+(1-2c)^2-(1-H)^2/2,
 \qquad x=0.389786.
$$
$h\le2K+1<2cn$. $H\ge x$ ise $b<2K$ olur. (2)'de kollarda ortalama alıp $K$ yerine $C$ kullanınca $0\ge B(H)+(1-H)/(2n)$. Oysa $B'(H)=c-H/2>0$ ve $B(x)>0$. Böylece her destekte $H<x$. Yakınların örtmesiyle her destekte $H>1-2x=0.220428=:u_0$ da geçerlidir. Artık bütün destekler için $K<b<2K$. İki kolun birinci kare ortalamasından ek $\delta^2/4$, ikinci kare ortalamasından en az $\delta^2/2$ kalır. İkincisinde $a=1-2c>0$ için $((a+\delta)_+^2+(a-\delta)_+^2)/2\ge a^2+\delta^2/2$ kullandık. Sonuçta
$$
               0\ge B(H)+\frac{1-H}{2n}+\frac34\delta^2 .                \tag{3}
$$

## 2. Birinci destekte hangi asimetri kalabilir?

$h=h_X$, $u$ yalnız $X$'e yakınların sayısı, $X$ dahil. $X$'ten $Y$ ve $Z$'ye iki kolda yalnız $X$'e yakın sayıları $v_1,v_2$, $X$ hariç. $d_i=t_i-v_i$, $d=d_1+d_2=h-u$. Özellikle $d_1$ hem $X$ hem $Y$'ye yakın etiketlerin tam sayısı. $U=u/n$, $D=(d_1-d_2)/(2n)$, $H=h_X/n$ olsun.
$$
   U\ge1-H_Y-H_Z>u_0,\qquad s=U-u_0\ge x-H_Y>0.                        \tag{4}
$$
Özel diyeceğimiz bu $u$ merkezde dış sınıflarda görülmeyen farklı pozitif uzunlukların toplamı $L$. [55b §4](../paralel55b/DIS.md) ile
$$
                      L\ge u^2/2+d^2/4-d/2-1/2-J .
$$
Kısaca, başlangıçta $X$'in en az $(h-1)/2$ uzunluğu, her özel konumun geriye giden $i$ uzunluğu ve karşı özel kirişlerin tam bir ucunda birer kayıt kullanılıyor. [İki kol leması §§1–3](../paralel45_sira/ISPAT.md) ile son kayıtlar o uçta birbirlerinden ve geri uzunluklardan farklı. Özel uzaklıklar $X$ yüksekliğinin üçte birinden küçük olduğundan özelden özele her kiriş dış uzunluklardan kısa. İlk $k_i=\min(k,v_i)$ yerde yalnız ileri yakınları alın, $k=\lfloor(d-1)_+/2\rfloor$. İki ucu da seçilmiş karşı kiriş yalnız bir kez kaybolabilir. Artış
$$
 k_1(t_1-v_2-k_1-1)+k_2(t_2-v_1-k_2-1)+k_1k_2
$$
değerinden küçük değildir. $d<u$ olduğu için en çok bir kesim kısalır. İkisi de $k$ ise artış en az $k(d-k-2)\ge d^2/4-d$, $J=0$. Birincisi kısa ise $J=(k-v_1)(d_1-v_2-1)_+$, öbür durum simetrik.

Özel merkezlerde iki eşuzaklık düzeyinin doğrusal alt hesabı $2b-3a_p$, aralarındaki açık kenarlarda alt hesap $b+1-a_p-a_q$. İki uçta $a_p\ge1$. Özel blok için toplam en az $3ub-5uC+5L-b+u+1$. Diğer $d$ yakın merkez yalnız birinci düzeyde $d(b-cn)+(d_1^2+d_2^2)/2$ getirir. Dış merkezlerden $s_b(s_b-1)\ge (b-cn)^2-1/4$. Üç grup ayrı, toplamları $\binom b2$ ile sınırlı. Açınca
$$
\begin{aligned}
0&\ge n^2\left[F(H,U)+D^2\right]-5J+n(-2H-1/2+6U)-7/4,\\
F(H,U)&=H^2+cH-5HU+c^2-2c+1/2+(2-4c)U+4U^2.
\end{aligned}                                                         \tag{5}
$$
Son doğrusal terim sabit çıkarıldıktan sonra bile pozitif, çünkü $44(5.5-14x)>7/4$. $h_0=(5u_0-c)/2=0.345295$, $e=H-h_0$ ile
$$
 F=P+e^2+(0.390749-5e)s+4s^2,\qquad P=-0.000613795389.
$$
$0.390749-5e>0.168$.

$J>0$ olsa örneğin $r=k-v_1>0$, $w=d_1-v_2-1>0$ ve $J=rw$. O zaman
$$
 r+w=k+d_1-u\le3d/2-u<(6.5x-2.5)n,
 \qquad n|D|\ge d_1-d/2>u-d>(2-5x)n .
$$
Bu nedenle $D^2-5J/n^2>(2-5x)^2-5(6.5x-2.5)^2/4>0.001$, (5) imkânsız. Öbür kesim kısa ise işaret tersine döner ve mutlak değer aynı işi görür. Demek ki $J=0$. (5) artık
$$
  |e|<0.025,\quad 0<s<0.004,\qquad
  0>-0.000615+e^2+(0.389-5e)s+D^2                                      \tag{6}
$$
verir.

## 3. Yeni adım, ikinci açıdan birinci kola geri koruma

$Y$'den $X$'e giden kolda yalnız $Y$'ye yakın bir $q$ alın. $|XY|=1$ ölçeğinde $r=|qY|$, $w=|qX|\ge\sin Y$. Orta açının alt sınırı $\angle YqX\ge\pi-Z$. $Y>45^\circ$ ve $Z\le Y$ olduğu için
$$
 1\ge r^2+w^2+2rw\cos Z\ge r^2+\sin^2Y+2r\sin Y\cos Y ,
$$
$$
 r\le\frac{\cos Y}{\sqrt{1+\sin^2Y}+\sin Y}
   <\frac{\sqrt3-1}{2}<\frac{\sin X}{2}=\frac{b_Y}{2}.
$$
Dolayısıyla $q$'dan $Y$ dahil geriye giden $i$ ayrı uzunluk en çok $r$ ve her dış uzunluk $b_Y-r$ veya daha büyük. Bu sonuç $Y$'nin yalnız $X$ yönündeki koluna uygulanıyor.

Bu kolda $t$ tane $Y$ yakını ve başta $v=t-d_1$ tane yalnız $Y$ yakını var. İleri ve geri uzunluklar kesişse bile $i$'inci satırda en az $\max(i,t-i)$ uzunluk dıştan ayrıdır. (2)'nin soluna yeni birinci düzey terimi
$$
                \sum_{i=1}^v(2i-t)_+\ge(v-t/2)_+^2
$$
eklenir. Son adım artan fonksiyonun sağ uç toplamıdır. Şimdi (3)'ü $Y$ için $\delta=(2t-h_Y+1)/n$ ile yazalım. $A=(H_Y-1/n)/4-d_1/n$ olsun. Ek terim normalize edilince $(A+\delta/4)_+^2$ verir. Kare tamamlayınca
$$
 \tfrac34\delta^2+(A+\delta/4)_+^2\ge\tfrac{12}{13}A_+^2.
$$
(4), (6) ve $B(x)>0$ ile
$$
 -B(H_Y)\le(c-x/2)(x-H_Y)+(x-H_Y)^2/4<0.218s.
$$
Ayrıca $d_1/n=(H-U)/2+D$, dolayısıyla
$$
 A\ge g-e/2-D-1/(4n),\qquad g=x/4-(h_0-u_0)/2=0.035013.
$$
$z=g-e/2-D$ için $z\le x/4$ çünkü $z=x/4-d_1/n-s/2$. Böylece $(z-1/(4n))_+^2\ge z_+^2-x/(8n)$. Bu kaybı (3)'teki $(1-H_Y)/(2n)$ karşılar. Sonuç
$$
                \boxed{s\ge4.2(0.035-e/2-D)_+^2.}                       \tag{7}
$$
Burada $0.218\cdot4.2<12/13$. Aynı $d_1$'in iki ayrı destekteki zorunluluğu (6) ile (7)'yi birbirine bağladı.

## 4. Son çelişki

$k'=4.2(0.389-5e)>0$ ve $a=0.035-e/2>0$. Her $D$ için $D^2+k'(a-D)_+^2\ge k'a^2/(1+k')$. (6) ve (7) birlikte
$$
 (e^2-0.000615)(1+k')+k'(0.035-e/2)^2<0
$$
gerektirir. Oysa $E=e-0.01<0.015$ konulursa sol taraf
$$
 -26.25E^3+2.98975E^2-0.002323E+0.000033163
 \ \ge\ 2.5E^2-0.002323E+0.000033163>0.
$$
Son ikinci derecenin ayıracı negatiftir. Çelişki (1)'i verir. $\square$

**(c)** İspatın tamamı dış hakem veya Lean tarafından doğrulanmadı. (7) yalnız ikinci desteğin tek kolunda fazladan ücret zorlar. Genel %42, yarı ispatı ve koordinatlı karşıörnek açık.

## 5. Tam denetimler

**(d)** Sürücü, simgesel ve Kartezyen yöntem, kesir ve kutupsal yöntem, çalışma kaydı. Çalıştırma komutu `python3 -B outputs/paralel56b/tekrar.py`.

* İlk program (5) ve (6)'yı simgesel olarak açıp kübik alt sınırın işaretini ayıraçla denetler. İkinci program kaynak toplamlarını kesirlerle ara değerlerden yeniden kurar ve kübiği on alt aralıkta Bernstein katsayılarıyla kontrol eder.
* $0\le v\le t\le160$ olan 13.041 kol çiftinin 6.480'inde yeni ücret pozitif. Açık satır toplamı ile çift ve tek $t$ için ayrı kapalı toplamlar aynı 7.261.920 birimi verdi.
* 33 köşenin tamamının çemberde olduğu ve yalnız desteklerin çemberde tutulup başka köşelerin çok az içeri kaydırıldığı iki seride, ilk köşeyi içeren 55'er dar destek üçgeni kontrol edildi. Birinci yöntem tüm sıralı üçlülerin yönünü ve uzaklıkların karelerini tamsayı koordinatlarda, ikinci yöntem yükseklikleri ve kirişleri kutupsal rasyonel ifadelerle hesaplar. Her seride 160 geri kayıt, üç pozitif ücretli yerleşim ve 12 yeni birim var. Bunlar karşıörnek veya genel ispatın sonlu tüketimi değildir.

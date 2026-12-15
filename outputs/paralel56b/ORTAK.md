> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# Üçüncü yaydaki hedefler ve ortak uçtan %41,1556

15 Aralık 2026 · B kolu · Yazılı ispat adayı

**(a,c)** [İkinci desteğin geri uzaklıkları](DIS.md) ispatını başlangıç alıp katsayıyı
$$
          \boxed{K\ge\left\lceil0.411556n-\tfrac12\right\rceil \quad(n\ge3)}
$$
düzeyine çıkarıyoruz. **(b)** Yeni bir adlı teorem öncülü yoktur. Ek geometrik kısıt, $Y$'nin iki kolunun aynı anda $X$'in dış merkezlerinde zorlanan uzaklık sayısına etkisidir. İspatın tamamı dış hakem veya Lean tarafından doğrulanmadı.

## 1. Kolları bağlayan temel gözlem

Önceki gösterimde $X\ge Y\ge Z$ üç destek açısı. $Y$'den $X$'e doğru bir kolda sıra $Y,p,q,X$ olsun. $y$ ise $YZ$ yayının bir ara köşesi. O halde
$$
               |py|=|pq|\quad\Longrightarrow\quad |Yy|<|Yq|.                 \tag{8}
$$
Çevre sırası $Y,p,q,y$ veya tersi. Kesişen köşegenlerin büyük toplamı $|Yq|+|py|>|Yy|+|pq|$ doğrudan (8)'i verir. Dolayısıyla (8) her açı sıralamasında ve her iki kol yönünde de geçerlidir. Burada açıların büyüklük sırası, yalnız $YX$ kolundaki özel köşelerin $b_Y/2$ içinde olmasını sağlamak için gerekiyor.

$Y$ desteğinin $YX$ ve $YZ$ kollarındaki yakın sayılarını $t,t'$ yazalım. $YX$ kolunda ilk $v=t-d_1$ etiket yalnız $Y$'ye yakın. Burada $d_1$ daha önceki gibi hem $X$ hem $Y$'ye yakın olanların sayısı. $YZ$ kolunda $|Yy|<b_Y/2$ olanların sayısı $w$. [Önceki §3](DIS.md) ile ilk koldaki $v$ etiketin tamamı da $b_Y/2$ içinde.

$X$'in dış etiketlerini $XY$ yayından $Y$'ye doğru başlayacak şekilde yazın. $Y$'den $X$ yönünde $i$'inci özel etiket $p$ için $X$-dış sıra indisi $l=v-i+1$. $p$'nin bu dış sırada önündeki $b-l$ hedefin $i$ tanesi $Y$ dahil $Y$'ye doğru, diğerleri $YZ$ ve $ZX$ yaylarında. $b=n-h_X$.

Şimdi $YX$ üzerinde $p$'nin **$X$ yönünde** geriye kalan $v-i$ özel hedef $q$'ya bakın. $p$'de bunların uzunlukları kendi aralarında farklı. [İleri yakınların korunması](DIS.md) ile her biri $Y$-dış hedeflerden kısa, dolayısıyla $ZX$ yayındaki hiçbir uzunlukla eşleşemez. $YZ$ üzerindeki bir eşleşmede (8) ile $|Yy|<|Yq|<b_Y/2$ olmalı. Böylece $b-l$ hedefin arasında bu $v-i$ uzunluğa temsilci verebilecek en çok $i+w$ aday var. Temsil edilmeyen en az $(v-2i-w)_+$ ayrı uzunluk, $p$'nin kendi $K$ sınırından düşer. Bunlar başka satırdan aktarılan eşuzak çiftler değildir.

Özellikle $b-K\ge v$ olduğunda her $p$'nin ileri dış eşuzaklıklarının eski alt sınırı $b-l-K\ge0$. O halde $X$'in dış eşuzaklık alt hesabına eklenebilen miktar
$$
 M=\sum_{i=1}^{v}(v-2i-w)_+\ge (v-w)_+^2/4-v/2.                           \tag{9}
$$
Bu son eşitsizlik $v-w$ çift ve tek için ayrı aritmetik dizilerden çıkar. $X$-dış sırasının her $p$'sinde aynı yöndeki sınıf sayısı küçüldü. Her ödemenin kullandığı hak [önceki §1](DIS.md) ile hâlâ $X$-yakınları taşıyan açık yaydaki tek haktır.

## 2. İki desteğin aynı sayılara getirdiği kısıtlar

Önceki ispatın (2)–(5) adımlarını şu tam sabitlerle kullanın.
$$
 \begin{aligned}
 c&=0.411556,&x&=0.389827,&u_0&=0.220346,\\
 h_0&=0.345087,&e&=H_X-h_0,&s&=U-u_0,\\
 P&=-0.000656131073,&\mu&=0.391109,&g&=x/4-(h_0-u_0)/2=0.03508625 .
 \end{aligned}
$$
$3\le n\le43$ yine aynı şekilde çıkar. $n\ge44$ için $B(x)>0$ ve $44(5.5-14x)>7/4$. $F=P+e^2+(\mu-5e)s+4s^2$, $\mu-5e>0.167$. Kısalan kol bedeli pozitifse $D^2-5J/n^2>(2-5x)^2-5(6.5x-2.5)^2/4>0.001$ yine imkânsız. (5) önce $J=0$ ve
$$
     |e|<0.026,\qquad s<0.004
$$
verir. $x-H_Y\le s$ olduğundan $-B(H_Y)<0.218s$. (3) ile $|\delta|<0.035$ ve ikinci düzeyde $|\delta|<1-2c$, burada $\delta=(t-t')/n$. Bu nedenle (3)'ün $3\delta^2/4$ terimini tam $5\delta^2/4$ alabiliriz. Ayrıca
$$
  v/n\le t/n<(x+0.035)/2<0.213<1-h_0-0.026-c<(b-K)/n.
$$
Bu, (9)'un uygulanması için gerekli eşitsizlik.

$A=(H_Y-1/n)/4-d_1/n$, $R=w/n-t'/(2n)$ ve $a=0.03508-e/2>0$. Önceki (5) hesabında $M$ eklenince
$$
 0>-0.000657+e^2+D^2+(0.391-5e)s
        +\tfrac14(A+3\delta/4-R)_+^2-0.107/n.                             \tag{10}
$$
Çünkü $A+3\delta/4-R=(v-w)/n$ ve $v/(2n)<0.107$. Diğer tarafta $Y$ için $v$ ve $w$ ön eklerindeki her satırda geriye $i$ adet farklı ve $Y$-dışlardan kısa uzunluk vardır. Her iki kolda ayrı ayrı önceki §3 uygulandığında
$$
 0.218s>\frac{1-H_Y}{2n}
       +\tfrac54\delta^2+(A+\delta/4)_+^2+R_+^2.                            \tag{11}
$$
$YZ$ kolunun tamamı için geriye korunma varsayımı yoktur.

## 3. Cebirsel denetim

$\lambda=(0.391-5e)/0.218>1$, $r=1/(1+4\lambda)$. (11)'i (10)'da kullanınca
$$
 \lambda R_+^2+\tfrac14(A+3\delta/4-R)_+^2\ge
            \lambda r(A+3\delta/4)_+^2.
$$
Ardından
$$
 \lambda\left[\tfrac54\delta^2+(A+\delta/4)_+^2+r(A+3\delta/4)_+^2\right]
      \ge L A_+^2,\qquad L=\frac{\lambda(44+80\lambda)}{30+84\lambda}.
$$
$A\le0$ açık. $A>0$ iken solda dışbükey ve türevli fonksiyonun minimumu $\delta=-4(1+3r)A/(21+9r)$ noktasında. Bu noktada iki pozitif kısım da sıkı pozitif ve doğrudan yerine koymak $L$'yi verir.

Aynı eşitsizliği doğrudan görmek için $t_*=9/(22+40\lambda)$ ve $P_*=(A+\delta/4)_+$, $U_*=(A+3\delta/4-R)_+$, $V_*=R_+$ alın. O zaman
$$
 A\le(1-t_*)P_*+t_*U_*+t_*V_*-(1+2t_*)\delta/4.
$$
Sağda $\lambda,1/4,\lambda,5\lambda/4$ ağırlıklarıyla kare tamamlama katsayısı
$$
 \frac{(1-t_*)^2+t_*^2}{\lambda}+4t_*^2+\frac{(1+2t_*)^2}{20\lambda}=1/L.
$$
Bu da $A>0$ durumunda dört kare toplamını doğrudan alttan sınırlar.

$z=g-e/2-D=x/4-d_1/n-s/2\le x/4$. $A\ge z-1/(4n)$ ve $z\ge a-D$. Bu nedenle $A_+^2\ge (a-D)_+^2-x/(8n)$. $L<2\lambda$ olduğundan kalan doğrusal pay $\lambda[(1-x)/2-x/4]-0.107>0$. $D^2+L(a-D)_+^2\ge L a^2/(1+L)$ ile
$$
 Q=(e^2-0.000657)(30+128\lambda+80\lambda^2)
      +\lambda(44+80\lambda)(0.03508-e/2)^2<0
$$
gerekir. $E=e-0.011<0.015$ koyarsak $Q$'nun azalan kuvvet katsayıları
$$
 \left(\frac{625000000}{11881},\frac{-125667500}{11881},
       \frac{29951832}{59405},\frac{971270761}{2970250000},
       \frac{1795187649}{928203125000}\right).
$$
İlk katsayı pozitif ve kübik ile ikinci derece terimlerinin toplamı $300E^2$'den küçük değil. Böylece $Q\ge300E^2-0.33|E|+0.001>0$. Çelişki iddiayı kanıtlar. $\square$

## 4. Daha uzun ön ekler için kullanılabilir genel biçim

**(a)** (8)'de $b_Y/2$ sınırı yok. $Y$-yakınlar arasında herhangi bir $\rho\le b_Y$ yarıçapı için iki kolda $|Yq|<\rho$ sayıları $w_X(\rho),w_Z(\rho)$ olsun. (9)'da her $1\le i\le v$ için $(v-2i-w)_+$ yerine
$$
   \max_{\rho\le b_Y}(w_X(\rho)-w_Z(\rho)-2i)_+
$$
yazılabilir. İleri $w_X(\rho)-i$ mesafesi için (8) aynı kanıtı verir. Aynı satırda farklı yarıçaplar için bu alt sınırlar toplanmaz.

Ayrıca herhangi bir desteğin bir yakın kolunda $z_0=1/2$, $z_{k+1}=(1+z_k^2)/2$, $w_{-1}=0$ ve $w_k=\#\{i:|Pq_i|<z_k b_P\}$ olsun, destek sayılmasın. $t$ kolun toplam yakın sayısı. $b>K$ ve $b<2K$ halinde o kolda (2)'ye eklenebilecek birinci düzey ücreti en az
$$
 (w_0-t/2)_+^2+
 \sum_{k\ge1}\left\lfloor\left(w_k-\tfrac12(t+w_{k-1})\right)_+^2\right\rfloor.
$$
$k=0$ önceki geriye korunma hesabıdır. $k\ge1$, $w_{k-1}<i\le w_k$ ve $w_{k-1}<j<i$ için $r_i=|Pq_i|$. Orta açının genişliğiyle $|q_i q_j|^2<r_i^2-r_j^2<(b_P-r_i)^2$. Bu nedenle $i-1-w_{k-1}$ adet ayrı geri uzunluk korunur. İleri uzunluk sayısına göre pozitif fark $(2i-t-w_{k-1}-1)_+$. Bu aritmetik dizinin toplamı tam olarak yazılan tabanlı karedir. Her konum yalnız bir eşik diliminde sayılır. $z_k\uparrow1$ olduğundan sonlu noktalar için seri bir yerden sonra sıfırdır.

**(c)** Bu genel biçim üstteki katsayıya katılmadı. Gözlenen farkın bütün çokgenlerde daha büyük olması gerektiğini henüz gösteremedik. %42 ve genel yarı problemi açık.

## 5. İki bağımsız tam hesap

**(d)** Sürücü, simgesel ve Kartezyen denetim, kesir ve kutupsal denetim, kayıt. Çalıştırma komutu `python3 -B outputs/paralel56b/tekrar.py`.

* İlk program $\delta$ minimumunu simgesel türevle, son çelişkiyi dördüncü derece katsayılarla denetler. İkinci program kaynak toplamlarının kesirli değerlerinden katsayıları yeniden kurar, $\delta$ minimumunu rasyonel ifadeye doğrudan koyar ve $E\le0$ ile $E\ge0$ bölgelerini ayrı karşılaştırır.
* Eşik dilimleri için $0\le w_{k-1}\le w_k\le t\le70$ koşullu 62.196 tamsayı düzeninde açık toplam ve kapalı aritmetik diziler toplam 4.023.306 birim verir. $0\le v,w\le100$ altında (9)'daki tamsayı ücretlerin toplamı iki hesapta 2.082.500.
* [İlk notun §5](DIS.md) kısmındaki iki 33 köşeli serinin her birinde 4.569 adet $p,q,y$ seçimi denetlendi. Tam çemberde dört, az içe kaydırmada sıfır eşleşme bulundu. Her iki seride de (9)'daki ücret toplamı 2 iken tüm yarıçapları kullanan §4 biçimi 31 birim verir. İlgili $YX$ uzunluklarının dış ileri sınıflarda gerçekten görülmeyen sayıları iki seride toplam 391 ve 396. İlk program eşitlikleri tamsayı koordinatlarda doğrudan arayıp yarıçap eşiklerini dener. İkincisi tam kesirli kutupsal kirişleri sınıflara ayırır ve yarıçapları sıralayarak ön ek farkını tarar. Bu testlerde uzunlukların temsil edilmemesi noktasal olarak denetlenir. Varsayımsal karşıörneğin $b-K\ge v$ koşulu geometrik testler için istenmedi.

> Earlier supporting note. The current bound is stated in the [release overview](../../README.md). Historical file references outside the release have been removed.

# Komşu köşelerde uzaklık sıraları ve beşte iki sınırı

14 Aralık 2026 · Doruk Yüksel · Araştırma notu

**(a) Temel matematik.** $P$, $n\ge3$ noktalı sıkı dışbükey düzlemsel bir çokgenin köşe kümesi. $D_p$, $p$'den diğer köşelere görülen farklı pozitif Öklid uzaklıklarının sayısı, $T=\sum_{p\in P}D_p$. Bu notta yalnızca sonlu sayma ve temel düzlem geometrisi kullanıyoruz.

$$
\boxed{5T\ge 2n^2-n\qquad(n\ge3).} \tag{1}
$$
Ek bir yerel hesapla
$$
\boxed{5T\ge 2n^2-4,\qquad
       \max_{p\in P}D_p\ge\left\lceil\frac{2n}{5}\right\rceil
       \qquad(n\ge4).} \tag{2}
$$

Kulakların tekil uzaklıkları ile daha güçlü ortalama sonucu da var.
$$\boxed{5T\ge2n^2+H\qquad (n\ge5).}$$

İkinci sonuçta $n=3$ istisnası gerekli. Eşkenar üçgenin her köşesinde yalnız bir pozitif uzaklık var. Genelin yarı sonucu ve dış bağımsız doğrulama açık. Öncelik iddiası yok.

## 1. Sıkı terslikler ve ikizkenarlar

Bir sınır kenarı $e=pq$ için
$$
 I_e=\#\{\{x,y\}\subset P: 
 (|px|-|py|)(|qx|-|qy|)<0\}.
$$
$x$ veya $y$ bu kenarın bir ucu olabilir. Özellikle $\{p,q\}$ daima sayılır. $B=\sum_{e} I_e$ olsun. Her pozitif uzaklık sınıfının büyüklüğünü $h$ ile yazalım. Toplarken aynı uzaklığın farklı merkezlerdeki sınıfları ayrıdır. 
$$Z=\sum_h\binom h2,\quad S=\#\{h=1\},\qquad H=\sum_{h\ge4}\binom{h-2}{2}.$$

Her sırasız $\{x,y\}$ çiftinin orta dikmesi çokgenin içinden geçer. Gerçekten $x,y$ bu doğrunun farklı açık yarı düzlemlerindedir ve iç noktalar iki tarafa da düşer. Doğru çokgeni bir kesitte, sınırı tam iki noktada keser. Bir sınır kenarı boyunca gidemez, çünkü o zaman destek doğrusu olurdu. Köşede kesişim tam bir eşuzak tanıktır. Bir kenarın açık kısmındaki kesişim tam bir sıkı tersliktir. İkincisi $|ux|^2-|uy|^2$ ifadesinin $u$'da afin olmasından çıkar. İki kesişimi bütün sırasız çiftler için sayınca
$$
 B+Z=n(n-1).
$$
Ayrıca $\binom h2=2h-3+(h-2)(h-3)/2$ ve $\sum h=n(n-1)$ olduğundan
$$
 \boxed{3T=n(n-1)+B+S+H.} \tag{3}
$$

## 2. Tek bir kenar için sayım

Kalan hedefler $X_e=P\setminus\{p,q\}$ olsun. Her $x\in X_e$ için $|px|$ ve $|qx|$'in artan farklı pozitif uzaklıklar içindeki sıra numaralarını $i_x,j_x$ yazın. Sıralarda $p$'deki $|pq|$, $q$'daki $|qp|$ da vardır. Hücreler
$$
 (i_x,j_x)\in\{1,\ldots,D_p\}\times\{1,\ldots,D_q\}
$$
birbirinden farklıdır. Gerçekten iki uzaklık aynı olsa hedefler $pq$ doğrusuna göre simetrik olurdu. Bütün kalan hedefler doğrunun aynı açık tarafındadır.

$J_e$ yalnız iki hedefin de $X_e$'de olduğu terslikleri saysın. Her terslik için iki hedeften birini silmek üzere işaretleyin. Bir hedef birden çok kez seçilebilir. En fazla $J_e$ hedef silinince geride iki koordinatta da karşılaştırılabilen bir zincir kalır. Zincirde iki ayrı hücrenin $i+j$ toplamları farklı olmak zorunda. Bu toplam $2$'den $D_p+D_q$'ya kadar değer alabilir. Dolayısıyla
$$
 n-2-J_e\le D_p+D_q-1-\epsilon_e,
 \qquad \epsilon_e=\mathbf1_{\{(1,1)\text{ hücresi boş}\}}.
$$

$C(p,q)=\#\{x\in X_e:|px|<|pq|\}$ olsun. İçinde tam bir uç bulunan terslikler, $C(p,q)+C(q,p)$ adettir. Örneğin $|px|<|pq|$ olunca çift $\{x,q\}$ sıkı terslik verir. $\{p,q\}$'yu da ekleyin. Böylece
$$
 \boxed{I_e\ge n-D_p-D_q+c_e+\epsilon_e,\qquad
 c_e=C(p,q)+C(q,p).} \tag{4}
$$
Her köşe tam iki kenarda sayıldığından $B\ge n^2-2T+\sum_e(c_e+\epsilon_e)$. (3) ile
$$
 \boxed{5T\ge2n^2-n+S+H+\sum_e(c_e+\epsilon_e).} \tag{5}
$$
Bu, (1)'i verir.

## 3. Kenar başına ek terim

$n\ge4$. $c_e+\epsilon_e=0$ olan kenarlara istisna diyelim. Böyle bir $e=pq$ iki ucunda da en kısa uzaklıktadır. $(1,1)$ hücresinde bir $x$ vardır. Dolayısıyla $d=|pq|=|px|=|qx|$ ve üçüncü köşe $x$ tektir.

**Ardışık üç köşe.** $x$, $p$ veya $q$'nun sınırda komşusuysa üç nokta bir ardışık eşkenar üçgen verir. Ortadaki köşenin dış dönüşü $120^\circ$. Toplam dönüş $360^\circ$ ve her dönüş pozitif olduğundan en fazla iki böyle orta köşe vardır. Her biri en fazla iki istisna kenar taşıyabilir. Bu durumda en fazla dört istisna kalır. Sayılarını $b\le4$ ile yazalım.

**Kalan istisnalar.** Şimdi $x$, $p$ ve $q$'nun ikisine de komşu olmasın. $x$'in sınır komşuları $r,s$ olsun. Gerekirse adları değiştirerek $x$'ten görülen iç açı içinde ışın sırasını $r,p,q,s$ alın. $|xr|\le d$ olsaydı $|pr|\ge d$ ile kosinüs teoreminden
$$
 \cos\angle rxp=\frac{|xr|^2+d^2-|pr|^2}{2d|xr|}
 \le\frac{|xr|}{2d}\le\frac12.
$$
Benzer biçimde $|xs|\le d$ olsaydı $\angle qxs\ge60^\circ$ olurdu. İki koşul birlikte olamaz, çünkü $\angle pxq=60^\circ$ eklenince iç açı en az $180^\circ$ olur. Dolayısıyla bir sınır komşusu, örneğin $r$, $|xr|>d$ sağlar. İstisnayı böyle bir $xr$ kenarına $x$ ucundan atayın. Bu alıcı kenar istisna olamaz.

Sabit bir $xr$ kenarına $x$ ucundan $k\ge1$ istisna atandıysa bu $k$ farklı sınır kenarının bütün uçları $x$'e $r$'den daha yakındır. $x$'e değmeyen sınır kenarları bir yol içindedir. Bunlardan $k$ tanesinin en az $k+1$ farklı ucu vardır. Böylece $C(x,r)\ge k+1$. Öteki uçtan atamalar $C(r,x)$ ile ayrıca sayılır. Toplam $k_e$ atama alan her istisna dışı $e$ için $c_e+\epsilon_e\ge1+k_e$. Sıfır atamada bu zaten tanımdır.

Her istisna dışı kenarın kendi 1 katkısını, ayrıca $b$ tanesi dışındaki bütün istisnaları karşılamış olduk. Sonuçta 
$$
 \sum_e(c_e+\epsilon_e)\ge n-b,\qquad
 \boxed{5T\ge 2n^2-b+S+H.} \tag{6}
$$
$5\max D_p\ge 5T/n\ge 2n-4/n$. $n\ge5$ iken solda tam sayı bulunması $5\max D_p\ge2n$ verir. $n=4$ için (1) ile $\max D_p\ge7/5$ ve dolayısıyla $\max D_p\ge2$. Bu da (2)'yi bitirir.

## 4. Tam üç elemanlı sınıflar

$A_3$ sınıfların tam üç elemanlı olanlarını saysın. $L=\sum_{h\ge4}(h-2)$. Sınıf büyüklüklerini toplamak
$$
 A_3+L=n(n-1)-2T+S
$$
verir. (6) ile $n\ge4$ için
$$
 \boxed{A_3-3S\le\frac{n^2-5n+2b-12S-2H}{5}-L<\frac{n^2}{5}.} \tag{7}
$$
$n=3$ için $A_3=0$. Dolayısıyla önceki iki eşiğin ilki bütün gerçek çokgenlerde tek başına imkânsızdır. İkinci eşik varsayımına gerek kalmadı.

**(c)** Bu yazılı çıkarım henüz bağımsız dış denetimden geçmedi. Sonlu örnek hesapları evrensel kanıtın yerine kullanılmıyor.

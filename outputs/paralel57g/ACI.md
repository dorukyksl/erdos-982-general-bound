# Orta açıdaki uzun özel yarıçapın en büyük açıda zorladığı üst sınır

15 Aralık 2026 · Tur 57, G kolu

## 1. Sonuç

**(a) Temel geometri.** [Yakınlık ve özel köşeler](../paralel56b/DIS.md) ile [yayların gösterimini](../paralel45_sira/ISPAT.md) kullanıyoruz. Sıkı dışbükey çokgenin en küçük çevreleyen diski üzerindeki üç temas köşesi dar açılı $XYZ$ üçgenini oluştursun. Köşe harfleri aynı zamanda $X\ge Y\ge Z$ açılarını göstersin. Üçgende $P$ yüksekliği $b_P$ olsun. Bir köşe $P$'ye uzaklığı $b_P$'den kesin küçükse $P$'ye yakındır. Yalnız $P$'ye yakınsa $P$-özeldir. $PR$ yayı üçüncü desteği taşımayan çokgen sınır yoludur.

$YZ$ yayında $|Yq|\ge b_Y/2$ olan bir $Y$-özel $q$ varsa bütün $X$-özel $p$ için
$$
\boxed{\quad \frac{|Xp|}{b_X}\le h_*<\frac9{100}<\frac1{11}<\frac1{10}<\frac19.\quad}
$$
Burada
$$
u_*=\frac{\sqrt{129}-9}{8},\qquad
h_*=\sqrt{(1-u_*)^2+\frac{2u_*^2}{1+u_*}}-(1-u_*).
$$
$h_*$ en iyi sabittir. $0.08945417290013<h_*<0.08945417290014$ ve özellikle $h_*>1/12$.

## 2. Bir yay üzerinde ikinci derece eşitsizlik

$P,R,S$ üç desteğin herhangi bir sıralanışı olsun. $P$-özel ara köşe $p$ karşı $RS$ yayında olamaz. Orada $RS$ doğrusunun $P$'ye göre karşı açık tarafındadır ve $|Pp|>b_P$ olur. Dolayısıyla $P$'nin kendisi dışında iki yönü incelemek yeterlidir.

$PR$ yayı üzerindeki $P$-özel ara köşe $p$ için $|PR|=1$ ölçeğinde $b_P=\sin R$, $b_R=\sin P$ ve $w=|Rp|\ge\sin P$. Köşe $p$ diskin içinde veya çemberde, $PR$ doğrusunun $S$ karşısındaki tarafındadır. Bu yüzden $\angle PpR\ge\pi-S$. Örneğin $Pp$ ışınını çemberle ikinci kesişimi $T$'ye kadar uzatınca $\angle PTR=\pi-S$ ve içteki $p$ için dış açı $\angle PpR$ daha büyüktür. $h=|Pp|/b_P$ alındığında kosinüs teoremi
$$
1\ge h^2\sin^2R+w^2+2h\sin R\,w\cos S
 \ge h^2\sin^2R+\sin^2P+2h\sin R\sin P\cos S
$$
verir. Demek ki
$$
G_{P,R,S}(h)=h^2\sin^2R+2h\sin R\sin P\cos S-\cos^2P\le0. \tag{1}
$$
$G$ negatif olmayan yarı eksende kesin artar. Pozitif kökü
$$
F(P,R,S)=\frac{\cos^2P}
{\sin R\left(\sqrt{\cos^2P+\sin^2P\cos^2S}+\sin P\cos S\right)}.
$$
Böylece hipotez $G_{Y,Z,X}(1/2)\le0$ gerektirir. Ayrıca $\sin Y\ge\sin Z$, $\cos Z\ge\cos Y$ olduğundan $h\ge0$ için $G_{X,Y,Z}(h)\ge G_{X,Z,Y}(h)$. İki yönün büyük sınırı $F(X,Z,Y)$'dir.

## 3. Tek parametreyle ispat

$\sin Z=\sin(X+Y)$ özdeşliğiyle
$$
u=\frac{\sin Y\cos X}{\sin Z},\qquad 1-u=\frac{\sin X\cos Y}{\sin Z}.
$$
İki sayı da pozitiftir. $\sin Z\le\sin Y$ olduğundan $\cos X\le u$, dolayısıyla
$$
\frac{\cos^2Y}{\sin^2Z}=\frac{(1-u)^2}{\sin^2X}
\le\frac{(1-u)^2}{1-u^2}=\frac{1-u}{1+u}. \tag{2}
$$
Sol tarafta paydayı $\sin^2Y$ ile büyütürsek $\cot^2Y\le(1-u)/(1+u)$, yani $\sin^2Y\ge(1+u)/2$ bulunur.

Hipotezi (1) ile $\sin^2Z$'ye bölüp (2)'yi kullanınca
$$
\frac14+u\le \frac{\cos^2Y}{\sin^2Z}\le\frac{1-u}{1+u}
\quad\Longrightarrow\quad
4u^2+9u-3\le0.
$$
Bu polinom $u>0$ için kesin artar. Dolayısıyla $u\le u_*<59/200$. Son kesirde polinomun değeri $31/10000$'dir.

Şimdi $h=F(X,Z,Y)$ ile (1)'in kök eşitliği
$$
h^2+2(1-u)h=\frac{\cos^2X}{\sin^2Z}
=\frac{u^2}{\sin^2Y}\le\frac{2u^2}{1+u}
$$
olur. Sabit $h>0$ için sol taraf $u$ ile azalır ve sağ taraf artar. Bu nedenle $h^2+2(1-u_*)h\le 2u_*^2/(1+u_*)$, yani $h\le h_*$. Eşitsizliklerin hepsi $F(Y,Z,X)\ge1/2$ varsayımından çıkmıştır.

Daha kısa bir rasyonel karşılaştırma için $d=9/100$ yazın. $0<u\le u_*$ iken
$$
\begin{aligned}
10^4(1+u)\left(d^2+2(1-u)d-\frac{2u^2}{1+u}\right)
&=1881+81u-21800u^2\\
&\ge1881-6350u>31/4.
\end{aligned}
$$
Özellikle $u=u_*$ için $h_*<d$ çıkar. Açıların $90^\circ$'ye uzaklığına veya $Z$'nin büyüklüğüne ilişkin sabit alt sınır kullanılmadı. $\sin Z>0$ ve $0<u<1$ bütün bölmeler için yeterlidir.

## 4. Eşitliğin gerçekleşmesi

$X=\arccos u_*$ ve $Y=Z=(\pi-X)/2$ alın. $0<u_*<1/2$ olduğundan $60^\circ<X<90^\circ$ ve üçgen istenen sırada dar açılıdır. Burada $u=u_*$, $\sin Z=\sin Y$, $\cos X=u$ ve $\sin^2Y=(1+u)/2$. (2) eşitliktir. $4u_*^2+9u_*-3=0$ ile $F(Y,Z,X)=1/2$, öbür kök hesabıyla $F(X,Z,Y)=h_*$ bulunur.

Üçgenin çevrel çemberinde $Z$'den küçük $ZY$ ve $ZX$ yayları boyunca uzaklığı tam $b_Z$ olan iki farklı ara nokta $q,p$ seçin. Her iki kiriş de $b_Z$'den uzun, yaylar yarım çemberden kısa ve $Z$'ye kiriş uzaklığı kesin artandır. (1)'i türetirken $q$ ve $p$ çemberde olduğundan açı eşitliği, $|Zq|=|Zp|=b_Z$ olduğundan da uzaklık eşitliği sağlanır. Sonuçta $|Yq|=b_Y/2$ ve $|Xp|=h_*b_X$. İki köşe $Z$'ye yakın sayılmaz. Her biri karşı yayda kaldığı üçüncü desteğe de uzaktır. Böylece $q$ gerçekten $Y$-özel ve $p$ gerçekten $X$-özeldir.

Bu beş nokta sıkı dışbükeydir. Üçgen dar açılı olduğundan çevrel merkezi üçgenin içindedir ve ilk üç temas çevrel diskin en küçük olmasını zorlar. Nitekim merkezi orijin alıp üç temasın orijini veren pozitif ağırlıklı ortalamasını kullanırsak, herhangi bir $C$ merkezine uzaklık karelerinin aynı ortalaması çevrel yarıçapın karesi artı $|C|^2$ olur. Eşitlik örneği çokgen koşullarını da sağlar.

## 5. Tam denetimler

**(d)** [tekrar.py](tekrar.py) iki ayrı cebirsel denetimi çalıştırır. Sonuçları [denetim.log](denetim.log) dosyasındadır. Depo kökünden çalıştırma komutu aşağıdadır.

    python3 -B outputs/paralel57g/tekrar.py

1. **Kotanjantlar.** $a=\cot X$, $b=\cot Y$, $t=a/b$, $s=b^2$, $\Delta=1-(1+2t)s\ge0$ alınır. Son işaret $\sin^2Y\ge\sin^2Z$ ile eşdeğerdir. SymPy (1)'i önce $(1+a^2)(1+b^2)$ ile çarpar. $Y$ hipotezi
$$
(1+t)(10t^2+3t-3)+4t^2\Delta\le0
$$
verdiğinden $t<209/500$. $X$'in $Z$ yönündeki kalıntısı $d=9/100$ için pozitif çarpan altında
$$
(1+t)(1881+3843t-19838t^2)+10^4t^2\Delta
$$
olur. Parantez konkav ve $[0,209/500]$ uçlarında pozitiftir. Öbür yönün farkı da denetlenir. Keskin örnekte $1/12$ ve $9/100$ işaretleri tam cebirsel sayılarla karşılaştırılır.

2. **Kartezyen hesap.** İkinci yöntem yalnız rasyonel aritmetik kullanır. $X=(0,0)$, $Y=(1,0)$, $Z=(p,q)$, $V=|XZ|^2\ge1$ alınır. $0<p<1$ ve $p=u$ olur. Doğrudan kenar uzunlukları ve nokta çarpımlarıyla yazılan kosinüs eşitsizliklerinde pozitif paydalar temizlenir. $Y$ için $1/2$ kalıntısının dört katı
$$
V(1-p)(4p^2+9p-3)+p^2(V-1)(1+4p)
$$
olur. $X$ için $Z$ yönündeki $d$ kalıntısı
$$
(1-p)(1881+81p-21800p^2)/10^4+(V-1)\left(d^2+2d(1-p)-p^2\right)
$$
olur. İkinci parantez $p<59/200$ için $1919/40000$'den büyüktür. Öbür yönde fazladan $q^2(V-1)(d^2+2d)$ vardır. Özdeşliklerin $(p,V,h)$ değişkenlerinde ayrı dereceleri en çok $(4,2,2)$'dir. Bu yüzden $5\times3\times3$ farklı çarpım ızgarasında tam eşitlik, her değişkende tek değişkenli polinom kök sayısı sınırıyla bütün özdeşlikleri kanıtlar. İşaretler tüm aralıkta kesirlerle denetlenir. Keskin sabitin yukarıdaki ondalık kuşatması da rasyonel uç işaretlerinden çıkar.

**(b)** Haricî bir araştırma teoremine bağımlılık yoktur. **(c)** Dış hakem ve biçimsel ispat denetimi yapılmadı. Sonuç yalnız belirtilen açısal koşulla ilgilidir. Erdős 982'nin genel yarı sınırı hakkında tek başına sonuç vermez.

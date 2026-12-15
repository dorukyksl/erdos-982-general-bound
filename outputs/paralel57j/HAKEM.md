# Tur 57j · İki kesimde karşı kirişlerin atanması

15 Aralık 2026. İç denetim. [57g](../paralel57g/ACI.md), [57h](../paralel57h/KORUMA.md), [55b](../paralel55b/DIS.md), [56b](../paralel56b/DIS.md) ve bu notların gerektirdiği [düzeltilmiş sıra leması](../paralel55a/IKIUC.md) ile [orman lemasının](../paralel56a/ORMAN.md) ilgili kısımlarını inceledim. Sonucu engelleyen bir hata bulmadım. Aşağıda gerekli yönlendirmeyi doğrudan veriyorum.

## 1. (a) Orman kökü seçmeden atama

$X\ge Y\ge Z$ dar açılı temas üçgeni, $b_X$ yükseklik, $r_y=|Xy|$ ve $V=\{r_y<b_X/3\}$ olsun. Her iki kolda da $y\in V$ kendi kolunun öbür ucu $R$ için $r_y<|yR|$ sağlar. Aynı kolun her kirişini, $X$'e değenler dahil, büyük yarıçaplı uca kaydedin. Bir satırdaki bu geri kayıtlar birbirinden farklıdır.

Karşı kol kirişi $yp$ için $d=|yp|$. Önce $d\le r_y$ olsun. $X$ başlangıç, $XR$ yatay, $\arg y=-\delta$, $\arg p=\theta>X$, $\psi=\angle yRX\le\delta$. Kosinüs teoremi $\alpha=\theta+\delta<90^\circ$ ve $\rho=r_p/r_y\le2\cos\alpha$ verir. Aynı koldaki $q$ daha önceyse $e=(y-q)/|y-q|$, sonraysa $e=(q-y)/|q-y|$ alın. Dışbükeylikten $\gamma=\arg e\in[-\delta,\psi]$. Dolayısıyla $\cos(\theta-\gamma)>0$ ve
$$
 (y-p)\cdot e/r_y
 =\cos(\delta+\gamma)-\rho\cos(\theta-\gamma)
 \ge-\cos(2\theta+\delta-\gamma)>1/2.
$$
Son açı $2\theta>120^\circ$ ile $2\alpha<180^\circ$ arasındadır. Önceki konumda $|yq|\le r_y$ olduğundan kare farkıyla $|qp|<d$, sonraki konumda $|qp|>d$. $q=X$ dahil, dolayısıyla $r_p<d$. Bu kirişi $p$'ye yazın. $d\le r_p$ durumunda yönleri değiştirin. 55a'daki $r_y>|Ry|$ uzatması gerekmez.

Şimdi $d>\max(r_y,r_p)$ olsun. İki uç birden kendi karşı kollarında ileride birer eş göremez. Yoksa $y',p'$ daha ileride ve $|py'|=|yp'|=d$ olsun. $\theta=X+\beta$, $\nu=\angle pSX$, $\arg(y'-y)=\gamma$, $\arg(p'-p)=X-\eta$ yazalım. Burada $S$ öteki destek. $\delta+\psi\le S$, $\beta+\nu\le R$, $\psi\le\delta$, $\nu\le\beta$ ve böylece $\gamma+\eta\le\psi+\nu\le (R+S)/2\le X$. Yön sırasından $\gamma>-\delta$, $\eta>-\beta$. Kare farkları
$$
 r_p\cos(X+\beta-\gamma)>r_y\cos(\delta+\gamma),\qquad
 r_y\cos(X+\delta-\eta)>r_p\cos(\beta+\eta)
$$
verir. Dört açı da $(0,180^\circ)$ içinde. İki sol açının her biri karşı sıranın sağ açısından küçük olamadığı için toplam çelişkidir. Kirişi ileride eş görmeyen uca kaydedin.

Böylece her karşı kayıt atandığı satırda karşı kolun o uzunluktaki **son temsilcisidir** ve satırın yarıçapından büyüktür. Bu, bütün geri kayıtları korur. Sıradan bir orman yönlendirmesinde geri kayıtların her birinin kendi büyük ucuna yazıldığı ayrıca gösterilmelidir. $V$ içi uzunluklar $2b_X/3$'ten küçük, dış hedeflerde görülenler daha büyüktür.

## 2. (a) İki satır kesimi

$h=1+t_1+t_2$ yakın, $w=1+w_1+w_2$ tane $V$ üyesi, $u=1+v_1+v_2$ tane $X$-özel olsun. $\ell_i=t_i-w_i$, $\ell=\ell_1+\ell_2$. $L_u,L_w$ ilgili satırlarda dış hedeflerde görülmeyen farklı uzunluk sayılarının toplamı.

57g varsayımında $X$-özellerin yarıçapları $0.09b_X$'ten küçüktür. Özel bir satırda kendi kolundaki $\ell_i$ ek hedeflerin her uzaklığı $(1/3-0.09)b_X>0.18b_X$ eşiğini geçer. Özelden özele değerler bu eşiğin altındadır. Ek hedefler ileri yakın olduklarından dıştan da ayrıdır. $v_1\ge v_2$, $\Delta=v_1-v_2$, $k=\lfloor\Delta/2\rfloor$ halinde ilk kolun ilk $k$ satırında yalnız ileri yakınları alın. Önceki atamada kayıp en fazla $kv_2$ karşı kiriş, $k(k+1)/2$ geri ve $k\ell_1$ ek kayıttır. Bu nedenle
$$
 L_u\ge (u^2+h-u-1)/2+v_1\ell_1+v_2\ell_2
       +k(w_1-v_1)+\Delta^2/4-\Delta/2 .
$$
Gerçekten $k(\Delta-k-1)\ge\Delta^2/4-\Delta/2$. Böylece $\min(v_1,v_2)\ell$ içeren daha zayıf sürüm de doğru.

$V$ için 55b §4'ün iki kesimini uygulayın. $k=\lfloor(\ell-1)_+/2\rfloor$, $a=\min(k,w_1)$, $b=\min(k,w_2)$, $x=k-a$, $y=k-b$. Atılmış karşı kayıt sayısı en çok $aw_2+bw_1-ab$. Dolayısıyla
$$
\begin{aligned}
 L_w&\ge (w^2+\ell-1)/2+f(a,b),\\
 f(a,b)&=a(t_1-w_2-a-1)+b(t_2-w_1-b-1)+ab\\
 &=k(\ell-k-2)-x(\ell_1-w_2-1)-y(\ell_2-w_1-1)+xy.
\end{aligned}
$$
Bu formül **iki kol birden kısaldığında da** geçerlidir. 56b §2'nin tek kısa kol formülü için $\ell<w$ yeterlidir. O koşul yoksa da $J=x(\ell_1-w_2-1)_++y(\ell_2-w_1-1)_+$ ile
$$
 L_w\ge w^2/2+\ell^2/4-\ell/2-1/2-J
$$
elde edilir. $L_u$ ve $L_w$ ayrı bütçe eşitsizliklerinde kullanılmalıdır.

## 3. (a,c,d) Diğer kontroller

57g'de $\cos X\le a=\sin Y\cos X/\sin Z$ ve $\sin^2Y\ge(1+a)/2$ geçişleri doğru. $4a^2+9a-3\le0$ ile $a<59/200$ ve $1881+81a-21800a^2\ge1881-6350a>31/4$ çıkıyor. 57h §1'de ilk kare için $b>K$ önceden bilinmese bile $b-K+t_i=n-1-K-t_j\ge n-1-2K>0$. İkinci düzeyde her birim aralığın sağ merkez ve açık kenar payları ayrı, $v$ sonrası düşük sol değer kullanmak güvenli. 55b ve 56b'deki dış hedef çiftinin aynı açık yayda en çok bir kez kullanılmasını sağlayan orta dikme hesabında hata bulmadım.

[Kesirli denetim](tekrar.py) · [Kayıt](denetim.log). İki geometri ailesinde, yansımalarla altı konumda, $d=r_y$ ve karşı tekrarı da içeren 22 karşı kiriş sınandı. 147.456 tamsayılı kesim düzeninde 2.968 kez iki kol birden kısaldı. İlk denetim kodunda $xy$ işaretini eksi yazınca açık toplam eşitliği bozuldu. Açılımı yeniden yapıp yukarıdaki artı işaretiyle doğruladım. 57h'nin iki kare açılımı, her değişkende en çok ikinci derece olan polinomlara üçer farklı kesir koyarak da doğrulandı. Bu denetim genel katsayının nihai cebir hesabını veya tam geometrinin makine ispatını kapsamıyor.

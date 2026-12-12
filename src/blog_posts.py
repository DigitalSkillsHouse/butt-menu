"""Launch blog posts (brief §7.7). Each body is a function of ctx so prices
always come from site_data.py. General food knowledge only — no invented
claims about the restaurant (sourcing, recipes, history, awards).

AZ versions are drafts for native-speaker review (brief §6).
"""


def _karahi_en(c):
    p, path = c["p"], c["path"]
    return f"""
<p>If you have searched for “karahi in Baku”, you probably already know the dish — or you have heard friends from Pakistan or India talk about it. This guide explains what a karahi is, how chicken karahi and mutton karahi differ, and what to order with it at Butt Karahi on Nizami Street.</p>

<h2>Karahi: the pan and the dish</h2>
<p>A <strong>karahi</strong> is a deep, round, two-handled cooking pan, a close cousin of the wok. The dish takes its name from the pan: meat is cooked fast over high heat with tomatoes, ginger, garlic, green chillies and spices, stirred and reduced until the sauce turns thick and glossy and clings to the meat. Traditionally it comes to the table in the same pan, still sizzling.</p>
<p>Karahi grew up in the roadside restaurants of Pakistan, where it is cooked to order — which is why it is often thought of as the dish that shows a kitchen’s skill. There are no long-simmered gravies to hide behind: just meat, heat, tomato and spice.</p>

<h2>Chicken karahi vs mutton karahi</h2>
<ul>
<li><strong>Chicken karahi</strong> is the classic, and the lighter of the two. Chicken cooks quickly, so the dish is bright, fresh and tomato-forward.</li>
<li><strong>Mutton karahi</strong> is richer and deeper in flavour. Mutton needs longer cooking, and the meat on the bone gives the sauce more body. It is the karahi to order for a special meal or a group.</li>
<li><strong>Chilli</strong> and <strong>tomato</strong> karahi are variations of the same dish, named for the ingredient that leads.</li>
</ul>

<h2>Karahi at Butt Karahi — prices</h2>
<p>Karahi is the dish we are named after, and it opens our menu. Signature karahi comes in two sizes, Medium and Large — ask our team about the portion size when you order.</p>
<ul>
<li>Chicken Karahi — {c['sz']('Chicken Karahi')}</li>
<li>Desi Chicken Karahi — {c['sz']('Desi Chicken Karahi')}</li>
<li>Chicken Chilli Karahi — {c['sz']('Chicken Chilli Karahi')}</li>
<li>Chicken Tomato Karahi — {p('Chicken Tomato Karahi')}</li>
<li>Mutton Karahi — {c['sz']('Mutton Karahi')}</li>
<li>Mutton Chilli Karahi — {c['sz']('Mutton Chilli Karahi')}</li>
<li>Mutton Tomato Karahi — {c['sz']('Mutton Tomato Karahi')}</li>
<li>Beef Karahi — {p('Beef Karahi')}</li>
</ul>
<p>See them all on our <a href="{path('karahi')}">karahi page</a>.</p>

<h2>What to eat with karahi</h2>
<p>Karahi is eaten with bread — tear a piece of naan, scoop up the meat and sauce. Good choices from our menu:</p>
<ul>
<li><strong>Naan</strong> ({p('Naan')}), <strong>Butter Naan</strong> ({p('Butter Naan')}) or <strong>Garlic Naan</strong> ({p('Garlic Naan')})</li>
<li><strong>Roti</strong> ({p('Roti')}) or <strong>Lacha Paratha</strong> ({p('Lacha Paratha')})</li>
<li><strong>Mint Raita</strong> ({p('Mint Raita')}) to cool things down</li>
<li><strong>Kachumber Salad</strong> ({p('Kachumber Salad')}) — chopped fresh vegetables</li>
<li>A <strong>Sweet Lassi</strong> ({p('Sweet Lassi')}) or <strong>Chai</strong> ({p('Chai')}) to finish</li>
</ul>

<h2>How many people does a karahi feed?</h2>
<p>That depends on the size and on how hungry your table is. A good rule for a group is one karahi plus bread, a rice dish such as <a href="{path('biryani')}">biryani</a>, and raita — then add a second karahi if you want both chicken and mutton. Our team will help you choose when you order.</p>

<h2>Where to find us</h2>
<p>Butt Karahi is at {c['ADDRESS']}. Call <a href="{c['TEL']}">{c['PHONE']}</a> to order, or see the <a href="{path('menu')}">full menu</a> with all 129 dishes and prices.</p>
"""


def _karahi_az(c):
    p, path = c["p"], c["path"]
    return f"""
<p>“Bakıda karahi” axtarırsınızsa, yəqin ki, bu yeməyi artıq tanıyırsınız — ya da Pakistan və Hindistandan olan dostlarınızdan eşitmisiniz. Bu bələdçi karahinin nə olduğunu, toyuq və quzu karahinin fərqini və Nizami küçəsindəki Butt Karahi-də onun yanında nə sifariş etməyi izah edir.</p>

<h2>Karahi: qazan və yemək</h2>
<p><strong>Karahi</strong> — dərin, dairəvi, iki qulplu qazandır, vokun yaxın qohumudur. Yemək adını bu qazandan alır: ət yüksək odda pomidor, zəncəfil, sarımsaq, yaşıl bibər və ədviyyatlarla tez bişirilir, sous qatılaşıb ətə hopana qədər qarışdırılır. Ənənəvi olaraq süfrəyə elə həmin qazanda, cızıldaya-cızıldaya gəlir.</p>
<p>Karahi Pakistanın yol kənarı restoranlarında yaranıb və orada sifarişlə bişirilir — buna görə də onu mətbəxin ustalığını göstərən yemək hesab edirlər. Burada uzun-uzadı bişən souslar yoxdur: yalnız ət, od, pomidor və ədviyyat.</p>

<h2>Toyuq karahi və quzu karahi</h2>
<ul>
<li><strong>Toyuq karahi</strong> klassik və daha yüngül seçimdir. Toyuq tez bişir, ona görə yemək təzə və pomidor dadlı olur.</li>
<li><strong>Quzu karahi (Mutton Karahi)</strong> daha zəngin və dərin dadlıdır. Quzu əti daha uzun bişirilir, sümüklü ət sousa daha çox dad verir. Xüsusi süfrə və ya qrup üçün seçiləsi karahidir.</li>
<li><strong>Chilli</strong> və <strong>tomato</strong> karahi eyni yeməyin variantlarıdır — adlarını əsas inqrediyentdən alırlar.</li>
</ul>

<h2>Butt Karahi-də karahi — qiymətlər</h2>
<p>Karahi adımızı daşıyan yeməkdir və menyumuz onunla başlayır. İmza karahi iki ölçüdə təqdim olunur: Orta və Böyük — sifariş zamanı porsiyanın ölçüsünü komandamızdan soruşun.</p>
<ul>
<li>Chicken Karahi — {c['sz']('Chicken Karahi')}</li>
<li>Desi Chicken Karahi — {c['sz']('Desi Chicken Karahi')}</li>
<li>Chicken Chilli Karahi — {c['sz']('Chicken Chilli Karahi')}</li>
<li>Chicken Tomato Karahi — {p('Chicken Tomato Karahi')}</li>
<li>Mutton Karahi (Quzu Karahi) — {c['sz']('Mutton Karahi')}</li>
<li>Mutton Chilli Karahi — {c['sz']('Mutton Chilli Karahi')}</li>
<li>Mutton Tomato Karahi — {c['sz']('Mutton Tomato Karahi')}</li>
<li>Beef Karahi — {p('Beef Karahi')}</li>
</ul>
<p>Hamısını <a href="{path('karahi')}">karahi səhifəmizdə</a> görün.</p>

<h2>Karahini nə ilə yemək olar</h2>
<p>Karahi çörəklə yeyilir — naandan bir tikə qopardın, əti və sousu onunla götürün. Menyumuzdan yaxşı seçimlər:</p>
<ul>
<li><strong>Naan</strong> ({p('Naan')}), <strong>Butter Naan</strong> ({p('Butter Naan')}) və ya <strong>Sarımsaqlı Naan</strong> ({p('Garlic Naan')})</li>
<li><strong>Roti</strong> ({p('Roti')}) və ya <strong>Lacha Paratha</strong> ({p('Lacha Paratha')})</li>
<li>Sərinlik üçün <strong>Mint Raita</strong> ({p('Mint Raita')})</li>
<li><strong>Kachumber Salad</strong> ({p('Kachumber Salad')}) — doğranmış təzə tərəvəzlər</li>
<li>Sonda <strong>Sweet Lassi</strong> ({p('Sweet Lassi')}) və ya <strong>Chai</strong> ({p('Chai')})</li>
</ul>

<h2>Bir karahi neçə nəfərə çatır?</h2>
<p>Bu, ölçüdən və süfrənizin nə qədər ac olmasından asılıdır. Qrup üçün yaxşı qayda: bir karahi, çörək, <a href="{path('biryani')}">biryani</a> kimi bir düyü yeməyi və raita — həm toyuq, həm quzu istəyirsinizsə, ikinci karahi əlavə edin. Sifariş zamanı komandamız seçimdə kömək edəcək.</p>

<h2>Bizi harada tapmaq olar</h2>
<p>Butt Karahi ünvanı: {c['ADDRESS']}. Sifariş üçün zəng edin: <a href="{c['TEL']}">{c['PHONE']}</a> və ya 129 yeməyin hamısı və qiymətləri ilə <a href="{path('menu')}">tam menyuya</a> baxın.</p>
"""


def _biryani_en(c):
    p, path = c["p"], c["path"]
    return f"""
<p>Biryani is one of the most-loved dishes of Pakistan and India — and one of the most-searched in Baku. Here is what biryani is, how it differs from pulao, and what to order at Butt Karahi on Nizami Street.</p>

<h2>What is biryani?</h2>
<p>Biryani is a rice dish built in layers. Long-grain basmati rice is part-cooked, then layered with a spiced meat or vegetable masala and steamed together in a sealed pot, so the rice takes on the flavour of the masala. A good biryani has separate, fragrant grains of rice, tender meat and pockets of spice in every spoonful.</p>
<p>There are many regional styles across Pakistan and India — some spicier, some more fragrant, some with potato, some without. What they share is the layering and the slow steaming at the end.</p>

<h2>Biryani or pulao?</h2>
<p>They look similar, but they are cooked differently. In a <strong>biryani</strong>, rice and masala are layered and steamed together. In a <strong>pulao</strong>, the rice is cooked in the meat’s own stock, so the flavour is milder and more savoury. If you like gentle flavours, try our Mutton Pulao ({p('Mutton Pulao')}); if you want spice, go for a biryani.</p>

<h2>Biryani at Butt Karahi — prices</h2>
<ul>
<li><strong>Chicken Biryani</strong> — {p('Chicken Biryani')}</li>
<li>Chicken Tikka Biryani — {p('Chicken Tikka Biryani')}</li>
<li>Mutton Biryani — {p('Mutton Biryani')}</li>
<li>Beef Biryani — {p('Beef Biryani')}</li>
<li>Fish Biryani — {p('Fish Biryani')}</li>
<li>Prawn Biryani — {p('Prawn Biryani')}</li>
<li>Vegetable Biryani — {p('Vegetable Biryani')}</li>
<li>Biryani Rice (rice only) — {p('Biryani Rice')}</li>
</ul>
<p>Our <a href="{path('biryani')}">biryani &amp; rice page</a> also lists pulao, fried rice and plain, saffron and zeera rice.</p>

<h2>Which biryani should I order?</h2>
<ul>
<li><strong>First time?</strong> Chicken Biryani — the classic, and the one most people compare.</li>
<li><strong>Want something richer?</strong> Mutton Biryani.</li>
<li><strong>Like grilled flavour?</strong> Chicken Tikka Biryani.</li>
<li><strong>Seafood?</strong> Fish Biryani or Prawn Biryani.</li>
<li><strong>Vegetarian?</strong> Vegetable Biryani, with a dal such as Dal Makhni ({p('Dal Makhni')}).</li>
</ul>

<h2>What to eat with biryani</h2>
<p>Biryani is a full meal on its own, but it is better with something cool and fresh beside it: <strong>Zeera Raita</strong> or <strong>Mint Raita</strong> ({p('Mint Raita')}), a <strong>Kachumber Salad</strong> ({p('Kachumber Salad')}) or an <strong>Onion Salad</strong> ({p('Onion Salad')}). For a group, pair a biryani with a <a href="{path('karahi')}">karahi</a> and naan, and finish with <strong>Gulab Jamun</strong> or <strong>Kheer</strong> ({p('Kheer')}).</p>

<h2>Order biryani in Baku</h2>
<p>Butt Karahi is at {c['ADDRESS']}. Call <a href="{c['TEL']}">{c['PHONE']}</a> to order, or browse the <a href="{path('menu')}">full menu</a>.</p>
"""


def _biryani_az(c):
    p, path = c["p"], c["path"]
    return f"""
<p>Biryani Pakistan və Hindistanın ən sevilən yeməklərindən biridir — və Bakıda ən çox axtarılanlardan biri. Bu yazıda biryaninin nə olduğunu, plovdan fərqini və Nizami küçəsindəki Butt Karahi-də nə sifariş etməyi danışırıq.</p>

<h2>Biryani nədir?</h2>
<p>Biryani qat-qat hazırlanan düyü yeməyidir. Uzundənli basmati düyüsü yarıya qədər bişirilir, sonra ədviyyatlı ət və ya tərəvəz masalası ilə qat-qat düzülür və bağlı qazanda birlikdə dəmə qoyulur — beləliklə, düyü masalanın dadını alır. Yaxşı biryanidə düyü dənələri ayrı-ayrı və ətirli, ət yumşaq olur, hər qaşıqda ədviyyat hiss olunur.</p>
<p>Pakistan və Hindistanda çoxlu regional üslub var — bəziləri daha acı, bəziləri daha ətirli, bəziləri kartofla, bəziləri kartofsuz. Hamısını birləşdirən qat-qat düzülmə və sonda yavaş dəmə qoyulmadır.</p>

<h2>Biryani, yoxsa plov?</h2>
<p>Bir-birinə bənzəyirlər, amma fərqli bişirilirlər. <strong>Biryanidə</strong> düyü və masala qat-qat düzülür və birlikdə dəmə qoyulur. <strong>Plovda (pulao)</strong> düyü ətin öz bulyonunda bişirilir, ona görə dadı daha yumşaq olur. Yumşaq dad sevirsinizsə, Mutton Pulao ({p('Mutton Pulao')}) sınayın; ədviyyat istəyirsinizsə, biryani seçin.</p>

<h2>Butt Karahi-də biryani — qiymətlər</h2>
<ul>
<li><strong>Toyuqlu Biryani (Chicken Biryani)</strong> — {p('Chicken Biryani')}</li>
<li>Chicken Tikka Biryani — {p('Chicken Tikka Biryani')}</li>
<li>Mutton Biryani — {p('Mutton Biryani')}</li>
<li>Beef Biryani — {p('Beef Biryani')}</li>
<li>Fish Biryani — {p('Fish Biryani')}</li>
<li>Prawn Biryani — {p('Prawn Biryani')}</li>
<li>Vegetable Biryani — {p('Vegetable Biryani')}</li>
<li>Biryani Rice (yalnız düyü) — {p('Biryani Rice')}</li>
</ul>
<p><a href="{path('biryani')}">Biryani və düyü səhifəmizdə</a> plov, qızardılmış düyü, sadə, zəfəranlı və zirəli düyü də var.</p>

<h2>Hansı biryanini sifariş edim?</h2>
<ul>
<li><strong>İlk dəfədir?</strong> Toyuqlu Biryani — klassik seçim.</li>
<li><strong>Daha zəngin dad?</strong> Mutton Biryani.</li>
<li><strong>Qril dadını sevirsiniz?</strong> Chicken Tikka Biryani.</li>
<li><strong>Dəniz məhsulları?</strong> Fish Biryani və ya Prawn Biryani.</li>
<li><strong>Vegetariansınız?</strong> Vegetable Biryani, yanında Dal Makhni ({p('Dal Makhni')}) kimi bir dal.</li>
</ul>

<h2>Biryani ilə nə yemək olar</h2>
<p>Biryani özü tam yeməkdir, amma yanında sərin və təzə bir şeylə daha yaxşıdır: <strong>Zeera Raita</strong> və ya <strong>Mint Raita</strong> ({p('Mint Raita')}), <strong>Kachumber Salad</strong> ({p('Kachumber Salad')}) və ya <strong>Onion Salad</strong> ({p('Onion Salad')}). Qrup üçün biryanini <a href="{path('karahi')}">karahi</a> və naan ilə birləşdirin, sonda <strong>Gulab Jamun</strong> və ya <strong>Kheer</strong> ({p('Kheer')}) sifariş edin.</p>

<h2>Bakıda biryani sifarişi</h2>
<p>Butt Karahi ünvanı: {c['ADDRESS']}. Sifariş üçün zəng edin: <a href="{c['TEL']}">{c['PHONE']}</a> və ya <a href="{path('menu')}">tam menyuya</a> baxın.</p>
"""


def _halal_en(c):
    path = c["path"]
    return f"""
<p>Looking for halal food in Baku? Azerbaijan is a Muslim-majority country and halal meat is widely available, but menus, kitchens and drinks lists differ from place to place — so it is always worth asking. Here is what “halal” means at Butt Karahi, and what you can eat with us on Nizami Street.</p>

<h2>What does halal mean?</h2>
<p>Halal means “permissible” in Arabic. For food, it means meat from animals slaughtered according to Islamic rules, and no pork or alcohol — in the dish, in the sauce or in the kitchen.</p>

<h2>Halal at Butt Karahi</h2>
<p><strong>All meat at Butt Karahi is halal. We serve no alcohol and no pork.</strong> That covers the whole menu — <a href="{path('karahi')}">karahi</a>, curries, nihari, <a href="{path('bbq')}">BBQ &amp; tandoori</a> and <a href="{path('biryani')}">biryani</a>. Read more on our <a href="{path('halal')}">halal page</a>.</p>

<h2>What to eat — Pakistani and Indian favourites</h2>
<ul>
<li><strong>Chicken Karahi</strong> — {c['sz']('Chicken Karahi')} (Medium / Large)</li>
<li><strong>Mutton Karahi</strong> — {c['sz']('Mutton Karahi')}</li>
<li><strong>Chicken Biryani</strong> — {c['p']('Chicken Biryani')}</li>
<li><strong>Butter Chicken</strong> — {c['p']('Butter Chicken')}</li>
<li><strong>Beef Nihari</strong> — {c['p']('Beef Nihari')}</li>
<li><strong>Chicken Tikka Boti</strong> — {c['p']('Chicken Tikka Boti')}</li>
<li><strong>Mango Lassi</strong> — {c['p']('Mango Lassi')} and <strong>Chai</strong> — {c['p']('Chai')}</li>
</ul>

<h2>Vegetarian too</h2>
<p>Our vegetarian, dal &amp; paneer section has 14 dishes, from Dal Tarka ({c['p']('Dal Tarka')}) to Palak Paneer ({c['p']('Palak Paneer')}).</p>

<h2>Find us</h2>
<p>Butt Karahi is at {c['ADDRESS']}. Call <a href="{c['TEL']}">{c['PHONE']}</a>, or see the <a href="{path('menu')}">full menu</a>.</p>
"""


def _halal_az(c):
    path = c["path"]
    return f"""
<p>Bakıda halal yemək axtarırsınız? Azərbaycan müsəlman əksəriyyətli ölkədir və halal ət geniş yayılıb, amma menyular, mətbəxlər və içki siyahıları yerdən yerə fərqlənir — ona görə soruşmaq həmişə yaxşıdır. Butt Karahi-də “halal”ın nə demək olduğunu və Nizami küçəsində bizdə nə yeyə biləcəyinizi danışırıq.</p>

<h2>Halal nə deməkdir?</h2>
<p>Halal ərəbcə “icazəli” deməkdir. Yemək üçün bu, İslam qaydalarına uyğun kəsilmiş heyvanların əti, donuz əti və spirtli içkinin olmaması deməkdir — yeməkdə, sousda və ya mətbəxdə.</p>

<h2>Butt Karahi-də halal</h2>
<p><strong>Butt Karahi-də bütün ətlər halaldır. Spirtli içki və donuz əti təqdim etmirik.</strong> Bu, bütün menyuya aiddir — <a href="{path('karahi')}">karahi</a>, kari, nihari, <a href="{path('bbq')}">BBQ və tandir</a> və <a href="{path('biryani')}">biryani</a>. Ətraflı: <a href="{path('halal')}">halal səhifəmiz</a>.</p>

<h2>Nə yemək olar — Pakistan və Hindistan sevimliləri</h2>
<ul>
<li><strong>Chicken Karahi</strong> — {c['sz']('Chicken Karahi')} (Orta / Böyük)</li>
<li><strong>Quzu Karahi (Mutton Karahi)</strong> — {c['sz']('Mutton Karahi')}</li>
<li><strong>Toyuqlu Biryani</strong> — {c['p']('Chicken Biryani')}</li>
<li><strong>Butter Çikən</strong> — {c['p']('Butter Chicken')}</li>
<li><strong>Beef Nihari</strong> — {c['p']('Beef Nihari')}</li>
<li><strong>Chicken Tikka Boti</strong> — {c['p']('Chicken Tikka Boti')}</li>
<li><strong>Mango Lassi</strong> — {c['p']('Mango Lassi')} və <strong>Chai</strong> — {c['p']('Chai')}</li>
</ul>

<h2>Vegetarian yeməklər də var</h2>
<p>Vegetarian, dal və paneer bölməmizdə 14 yemək var — Dal Tarka ({c['p']('Dal Tarka')}) ilə başlayıb Palak Paneer ({c['p']('Palak Paneer')}) ilə bitir.</p>

<h2>Bizi tapın</h2>
<p>Butt Karahi ünvanı: {c['ADDRESS']}. Zəng edin: <a href="{c['TEL']}">{c['PHONE']}</a> və ya <a href="{path('menu')}">tam menyuya</a> baxın.</p>
"""


POSTS = [
    {
        "key": "karahi",
        "en": {
            "path": "/blog/what-is-karahi/",
            "title": "What Is Karahi? Chicken vs Mutton Karahi | Butt Karahi Baku",
            "title_h1": "What Is Karahi? Chicken Karahi vs Mutton Karahi in Baku",
            "desc": "What karahi is, how chicken and mutton karahi differ, what to eat with it and what it costs at Butt Karahi, Nizami Street, Baku — from 25 ₼.",
            "summary": "The pan, the dish, chicken vs mutton, and what to order with it — with our karahi prices.",
            "body": _karahi_en,
        },
        "az": {
            "path": "/az/blog/karahi-nedir/",
            "title": "Karahi Nədir? Bakıda Toyuq və Quzu Karahi | Butt Karahi",
            "title_h1": "Karahi Nədir? Bakıda Toyuq Karahi və Quzu Karahi",
            "desc": "Karahi nədir, toyuq və quzu karahi necə fərqlənir, onu nə ilə yemək olar və Butt Karahi-də (Nizami küçəsi, Bakı) qiyməti — 25 ₼-dan.",
            "summary": "Qazan, yemək, toyuq və quzu fərqi və yanında nə sifariş etmək — karahi qiymətlərimizlə.",
            "body": _karahi_az,
        },
    },
    {
        "key": "halal",  # built only when PENDING["halal_confirmed"] is True
        "en": {
            "path": "/blog/halal-food-baku/",
            "title": "Halal Food in Baku: Pakistani & Indian on Nizami Street",
            "title_h1": "Halal Food in Baku: Where to Eat Pakistani & Indian Food on Nizami Street",
            "desc": "Halal food in Baku: what halal means, and halal Pakistani & Indian food at Butt Karahi on Nizami Street — karahi, biryani, BBQ. No alcohol, no pork.",
            "summary": "What halal means, and halal karahi, biryani and BBQ on Nizami Street.",
            "body": _halal_en,
        },
        "az": {
            "path": "/az/blog/bakida-halal-yemek/",
            "title": "Bakıda Halal Yemək: Pakistan və Hindistan | Butt Karahi",
            "title_h1": "Bakıda Halal Yemək: Nizami Küçəsində Pakistan və Hindistan Mətbəxi",
            "desc": "Bakıda halal yemək: halal nə deməkdir və Nizami küçəsindəki Butt Karahi-də halal Pakistan və Hindistan yeməkləri. Spirtli içki və donuz əti yoxdur.",
            "summary": "Halal nə deməkdir; Nizami küçəsində halal karahi, biryani və BBQ.",
            "body": _halal_az,
        },
    },
    {
        "key": "biryani",
        "en": {
            "path": "/blog/chicken-biryani-baku/",
            "title": "Chicken Biryani in Baku: What to Order | Butt Karahi",
            "title_h1": "Chicken Biryani in Baku: What to Order at Butt Karahi",
            "desc": "What biryani is, biryani vs pulao, and which biryani to order at Butt Karahi, Nizami Street, Baku — chicken biryani 18 ₼, plus mutton, fish and prawn.",
            "summary": "Biryani vs pulao, which biryani to pick, and what to eat with it.",
            "body": _biryani_en,
        },
        "az": {
            "path": "/az/blog/bakida-toyuqlu-biryani/",
            "title": "Bakıda Toyuqlu Biryani: Nə Sifariş Etməli | Butt Karahi",
            "title_h1": "Bakıda Toyuqlu Biryani: Butt Karahi-də Nə Sifariş Etməli",
            "desc": "Biryani nədir, biryani və plov fərqi və Butt Karahi-də (Nizami küçəsi, Bakı) hansı biryanini seçmək — toyuqlu biryani 18 ₼, quzu, balıq və krevet.",
            "summary": "Biryani və plov fərqi, hansı biryanini seçmək və yanında nə yemək.",
            "body": _biryani_az,
        },
    },
]

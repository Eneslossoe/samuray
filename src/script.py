# -*- coding: utf-8 -*-
"""
"Samuray Japonya'sında Bir Ronin Olsaydın?" — senaryo ve sahne planı.

Her sahne:
  id     : benzersiz ad
  vis    : scenes.py içindeki çizim fonksiyonunun adı
  music  : müzik ruh hali (audio.py)
  amb    : ortam sesi (audio.py)
  lines  : anlatım cümleleri (ekranda/altyazıda görünen yazım)
  dur    : anlatım yoksa sahne süresi (sn)
  sfx    : [(satır_indeksi, gecikme_sn, efekt_adı), ...]
"""

TITLE = "Samuray Japonya'sında Bir Ronin Olsaydın Hayatın Nasıl Olurdu?"

SCENES = [
    # ------------------------------------------------------------------ GİRİŞ
    dict(id="cold_open", vis="battlefield", music="mystery", amb="wind", lines=[
        "Yıl 1600. Japonya'nın kalbinde, Sekigahara ovasında sabah sisi yavaşça dağılıyor.",
        "Yerde kırık mızraklar, yırtık sancaklar ve sahibini kaybetmiş atlar var. Bir gün önce burada, Japonya'nın kaderini belirleyen savaş yapıldı.",
        "Ve sen... kaybeden taraftaydın. Hayatını adadığın efendin, bu savaşta her şeyini kaybetti.",
        "Elinde hâlâ iki kılıç var. Ama artık bir samuray değilsin. Sen bir ronin'sin.",
    ], sfx=[(3, 1.2, "shing")]),
    dict(id="hook", vis="hook_split", music="mystery", amb="none", lines=[
        "Peki, Samuray Japonya'sında bir ronin olsaydın hayatın nasıl olurdu? Ne yerdin, nerede uyurdun, nasıl para kazanırdın?",
        "Ve bütün bunlar, ülkeyi yöneten Şogun'un hayatıyla karşılaştırıldığında nasıl görünürdü? Hadi, zamanda bir kırık açalım ve öğrenelim.",
    ]),
    dict(id="title", vis="title_card", music="epic", amb="none", lines=[], dur=5.5,
         sfx=[(-1, 0.0, "taiko_big"), (-1, 0.35, "shing"), (-1, 0.9, "crack")]),

    # ------------------------------------------------------------- BÖLÜM 1
    dict(id="ch1", vis="chapter", music="calm", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 1", "DALGA ADAM"), sfx=[(-1, 0.1, "gong")]),
    dict(id="meaning", vis="wave_kanji", music="calm", amb="sea", lines=[
        "Önce şu kelimeyle başlayalım: Ronin. Japoncada bu kelime, dalga adam anlamına gelir.",
        "Tıpkı denizdeki bir dalga gibi, nereye gideceği belli olmayan, sürüklenen bir insan.",
    ]),
    dict(id="pyramid", vis="pyramid", music="calm", amb="none", lines=[
        "Samuray Japonya'sında toplum, katı bir merdiven gibiydi. En tepede imparator ve ülkeyi fiilen yöneten Şogun vardı.",
        "Onların altında toprak sahibi lordlar, yani daimyolar. Daha aşağıda samuraylar, sonra köylüler, zanaatkârlar ve en altta tüccarlar.",
    ], sfx=[(0, 0.4, "pop"), (1, 0.2, "pop")]),
    dict(id="bond", vis="lord_bond", music="calm", amb="birds", lines=[
        "Bir samurayın bütün hayatı efendisine bağlıydı. Maaşını efendisi öderdi, evini efendisi verirdi. Hatta onurunu bile efendisi sayesinde taşırdı.",
        "Efendisi olmayan bir samuray ise bu merdivenden düşmüş biri gibiydi. Ne tam bir samuray, ne de sıradan bir halk insanı.",
    ], sfx=[(1, 0.6, "whoosh")]),
    dict(id="map", vis="map_sekigahara", music="tense", amb="none", lines=[
        "Sekigahara'yı kazanan Tokugawa Ieyasu, savaştan sonra kendisine karşı savaşan lordları cezalandırdı. Yaklaşık doksan daimyo ailesinin toprakları ya tamamen elinden alındı ya da küçültüldü.",
        "Bu, bir anda on binlerce samurayın işsiz kalması demekti. Tarihçilere göre on yedinci yüzyılın ilk yarısında, Japonya'da yüz binlerce ronin dolaşıyordu.",
    ], sfx=[(0, 0.5, "drum"), (1, 0.3, "drum")]),
    dict(id="shogun_rise", vis="shogun_rise", music="epic_soft", amb="none", lines=[
        "Bu sırada Ieyasu, 1603 yılında Şogun ilan edildi ve iki yüz altmış yıldan fazla sürecek Tokugawa döneminin temellerini attı.",
        "Yani sen yollara düşerken, karşı taraf Japonya'nın en güçlü adamı oluyordu.",
    ], sfx=[(0, 0.2, "gong")]),

    # ------------------------------------------------------------- BÖLÜM 2
    dict(id="ch2", vis="chapter", music="calm", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 2", "KILIÇ VE PİRİNÇ"), sfx=[(-1, 0.1, "gong")]),
    dict(id="appearance", vis="appearance", music="calm", amb="birds", lines=[
        "Şimdi aynaya bakalım. Bir ronin olarak ilk dikkat çeken şey, kılıçların. Belinde hâlâ uzun kılıç katana ve kısa kılıç wakizashi var.",
        "Bu iki kılıca daisho denir ve sadece samuray sınıfı taşıyabilirdi. Köylülerin kılıç taşıması yıllar önce yasaklanmıştı.",
        "Ama gerisi o kadar parlak değil. Samuraylar başlarının ön kısmını tıraş eder, arkadaki saçı topuz yaparlardı. Ronin'ler ise çoğu zaman bu tıraşı bırakırdı.",
        "Dağınık saçlar, eskimiş bir kimono ve hasır bir şapka. İnsanlar seni uzaktan görünce hemen anlardı: Bu adamın efendisi yok.",
    ], sfx=[(0, 2.0, "shing"), (2, 0.2, "pop"), (3, 0.2, "pop")]),
    dict(id="clothes", vis="clothes_split", music="calm", amb="none", lines=[
        "Şogun ise ipek giysiler içinde, etrafında yüzlerce hizmetkârla, Japonya'nın en büyük kalelerinden birinde yaşıyordu.",
    ]),
    dict(id="koku", vis="koku_chart", music="playful", amb="none", lines=[
        "Peki ya para? Samurayların maaşı genellikle altınla değil, pirinçle ödenirdi. Pirinç, koku denen bir ölçüyle hesaplanırdı.",
        "Bir koku, aşağı yukarı bir insanın bir yıl boyunca yiyebileceği pirinç miktarıydı.",
        "Sıradan bir samuray belki yılda birkaç düzine koku alırdı. En büyük daimyolar ise yüz binlerce koku değerinde topraklara sahipti. Tokugawa ailesinin toprakları ise milyonlarca koku değerindeydi.",
    ], sfx=[(2, 0.3, "pop"), (2, 3.0, "pop"), (2, 7.0, "pop")]),
    dict(id="zero", vis="zero_koku", music="sad", amb="wind", lines=[
        "Sen ise bir ronin olarak hiçbir şey almıyorsun. Sıfır koku. Ne maaş var, ne ev, ne de seni koruyacak bir efendi.",
        "Bütün servetin, sırtındaki giysiler ve belindeki kılıçlar.",
    ], sfx=[(0, 1.6, "fail")]),

    # ------------------------------------------------------------- BÖLÜM 3
    dict(id="ch3", vis="chapter", music="calm", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 3", "SOFRA VE EV"), sfx=[(-1, 0.1, "gong")]),
    dict(id="food", vis="food_split", music="playful", amb="none", lines=[
        "Karnın acıktı. Bir ronin'in sofrasında ne vardı? Şanslıysan bir kase pirinç, biraz miso çorbası ve turşu.",
        "Ama pirinç pahalıydı. Bu yüzden çoğu zaman darı ya da arpa gibi ucuz tahıllarla idare ederdin. Balık ise ancak özel günlerde.",
        "Aynı anda Edo kalesinde, Şogun'un önüne küçük tabaklarla dolu tepsiler gelirdi. Ama zehirlenme korkusuyla her yemek önce başkaları tarafından tadılırdı.",
        "Bu kontroller yüzünden Şogun'un yemeği, ona ulaşana kadar çoğu zaman soğumuş olurdu. Yani en güçlü adam bile sıcak bir yemeği özlüyordu.",
    ], sfx=[(2, 0.2, "whoosh")]),
    dict(id="edo", vis="edo_night", music="night", amb="crickets", lines=[
        "Geceleri nerede uyurdun? Pek çok ronin şehirlere, özellikle de hızla büyüyen Edo'ya, yani bugünkü Tokyo'ya giderdi.",
        "Orada nagaya denen uzun, ahşap sıra evlerde küçük bir oda kiralarlardı. Duvarlar o kadar inceydi ki komşunun horlamasını bile duyardın.",
        "Tuvalet ortak, su kuyusu ortak, yangın tehlikesi ise her an kapıdaydı. Edo'da yangınlar o kadar sık çıkardı ki halk onlara, Edo'nun çiçekleri derdi.",
    ], sfx=[(1, 3.6, "snore"), (2, 3.5, "fire_bell")]),

    # ------------------------------------------------------------- BÖLÜM 4
    dict(id="ch4", vis="chapter", music="playful", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 4", "HAYATTA KALMAK"), sfx=[(-1, 0.1, "gong")]),
    dict(id="job_guard", vis="job_yojimbo", music="playful", amb="market", lines=[
        "Hayatta kalmak için para kazanmalıydın. Peki bir ronin ne iş yapabilirdi?",
        "Birinci seçenek: Koruma olmak. Zengin tüccarlar, yolculuklarında ya da dükkânlarında onları koruyacak bir kılıç ustası arardı. Buna yojimbo denirdi.",
        "İşin ironik tarafı şuydu: Toplum merdiveninin en altındaki tüccarlar, senin gibi bir savaşçıya maaş ödüyordu.",
    ], sfx=[(1, 0.1, "pop"), (2, 2.0, "coins")]),
    dict(id="job_teach", vis="job_teacher", music="calm", amb="none", lines=[
        "İkinci seçenek: Öğretmenlik. Okuma yazma bilen ronin'ler, tapınak okullarında çocuklara ders verirdi.",
        "Bazıları ise bir kılıç okulu, yani dojo açarak öğrenci yetiştirirdi.",
    ], sfx=[(0, 0.1, "pop"), (1, 0.5, "kiai")]),
    dict(id="job_craft", vis="job_craft", music="sad", amb="rain", lines=[
        "Üçüncü seçenek ise en mütevazı olanı: El işi. Pek çok yoksul ronin, evinde kâğıt şemsiye, fener ya da hasır sandalet yaparak geçinirdi.",
        "Bir zamanlar savaş alanında at süren bir adam, şimdi şemsiye yapıştırıyordu.",
    ], sfx=[(0, 0.1, "pop")]),
    dict(id="job_bandit", vis="job_bandit", music="tense", amb="wind", lines=[
        "Ve son seçenek, en karanlık olanı. Bazı ronin'ler haydut oldu. Yolları kesip yolcuları soydular.",
        "Bu yüzden halk, ronin'lere hem saygıyla hem de korkuyla bakardı.",
    ], sfx=[(0, 0.1, "pop"), (0, 2.4, "shing")]),

    # ------------------------------------------------------------- BÖLÜM 5
    dict(id="ch5", vis="chapter", music="calm", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 5", "YOLLARDA"), sfx=[(-1, 0.1, "gong")]),
    dict(id="road", vis="road_travel", music="calm", amb="birds", lines=[
        "Belki de şehirde kalmak yerine yollara düştün. Bazı ronin'ler ülkeyi dolaşarak kılıç becerilerini geliştirirdi. Buna savaşçı hac yolculuğu, yani musha shugyo denirdi.",
    ]),
    dict(id="checkpoint", vis="checkpoint", music="tense_soft", amb="wind", lines=[
        "Ama yolculuk kolay değildi. Tokugawa yönetimi ana yolların üzerine kontrol noktaları kurmuştu. Buradan geçmek için izin belgesi göstermen gerekiyordu.",
        "Efendisi olmayan bir ronin, görevlilerin en çok şüphelendiği kişilerden biriydi.",
    ]),
    dict(id="musashi", vis="musashi", music="epic_soft", amb="wind", lines=[
        "Bu yolda yürüyenlerin en ünlüsü, Miyamoto Musashi'dir. Gençliğinde Sekigahara'da savaştığı söylenir.",
        "Sonra ülkeyi dolaşıp altmıştan fazla düello yaptı ve kendi anlatımına göre hiçbirini kaybetmedi.",
    ], sfx=[(1, 0.3, "drum"), (1, 1.0, "drum")]),
    dict(id="duel", vis="ganryujima", music="tense", amb="sea", lines=[
        "En ünlü düellosu, 1612 yılında küçük bir adada, usta kılıççı Sasaki Kojiro ile yaptığı karşılaşmaydı.",
        "Efsaneye göre Musashi bilerek geç geldi, kayıktaki bir kürekten oyduğu tahta kılıçla dövüştü ve kazandı.",
        "Hayatının sonunda yazdığı Beş Halka Kitabı, bugün hâlâ okunuyor.",
    ], sfx=[(1, 3.8, "clash"), (2, 0.0, "page")]),

    # ------------------------------------------------------------- BÖLÜM 6
    dict(id="ch6", vis="chapter", music="tense", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 6", "OSAKA: SON ŞANS"), sfx=[(-1, 0.1, "gong")]),
    dict(id="osaka_call", vis="osaka_call", music="tense", amb="crowd", lines=[
        "Yıllar geçti. 1614 yılında beklenmedik bir fırsat çıktı. Eski hükümdar ailesinin varisi Toyotomi Hideyori, Osaka kalesinde Tokugawa'ya karşı direniyordu ve ronin'leri yanına çağırıyordu.",
        "Ülkenin dört bir yanından yaklaşık yüz bin kişilik bir ordu Osaka'da toplandı ve bu ordunun büyük kısmı ronin'lerdi. Senin için bu, onurunu geri kazanmanın son şansıydı.",
    ], sfx=[(1, 0.4, "drum")]),
    dict(id="osaka_battle", vis="osaka_battle", music="battle", amb="fire", lines=[
        "Bu savaşta, ronin komutanların en ünlüsü Sanada Yukimura, Tokugawa karargâhına öyle sert bir saldırı yaptı ki, Ieyasu'nun neredeyse kaçmak zorunda kaldığı anlatılır.",
        "Ama Tokugawa ordusu çok daha büyüktü. 1615 yılında Osaka kalesi düştü. Ronin'lerin büyük bölümü ya savaşta öldü ya da yeniden yollara dağıldı.",
    ], sfx=[(0, 0.2, "battle_cry"), (0, 3.5, "clash"), (1, 3.0, "boom")]),

    # ------------------------------------------------------------- BÖLÜM 7
    dict(id="ch7", vis="chapter", music="sad", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 7", "BARIŞIN BEDELİ"), sfx=[(-1, 0.1, "gong")]),
    dict(id="peace", vis="peace", music="sad", amb="birds", lines=[
        "Osaka'dan sonra Japonya'da iki yüz yılı aşkın bir barış dönemi başladı. Barış herkes için iyi bir haber gibi görünür. Ama bir savaşçı için barış, işsizlik demekti.",
        "Savaş olmayan bir dünyada, kılıç ustalığına kimin ihtiyacı vardı?",
    ]),
    dict(id="keian", vis="keian_plot", music="tense_soft", amb="crickets", lines=[
        "Ronin sayısı arttıkça yönetim de onlardan korkmaya başladı. 1651 yılında, askeri strateji hocası Yui Shosetsu ve yanındaki ronin'ler, Şogunluğa karşı bir darbe planladı.",
        "Ancak plan, ihanet yüzünden son anda ortaya çıktı ve başarısız oldu.",
        "Bu olay yönetimi düşündürdü. Ronin sorunu büyümesin diye kurallar yumuşatıldı. Artık ölüm döşeğindeki bir lord evlat edinebilecek, böylece ailesinin toprakları elinden alınmayacak ve samurayları ronin olmayacaktı.",
    ], sfx=[(1, 0.2, "drum"), (2, 6.0, "stamp")]),
    dict(id="fate", vis="fate", music="sad", amb="none", lines=[
        "Peki senin sonun ne olurdu? Gerçekçi olalım. Çok az ronin yeni bir efendi bulabildi.",
        "Pek çoğu kılıçlarını bir kenara bırakıp köylü, zanaatkâr ya da tüccar oldu. Bazıları rahip olup tapınaklara çekildi. Bazıları ise yoksulluk içinde, kimsenin hatırlamadığı bir hayat sürdü.",
        "Bu arada Edo kalesinde hayat devam ediyordu. Tokugawa ailesi, Japonya'yı 1867 yılına kadar tam on beş Şogun ile yönetti.",
    ], sfx=[(1, 0.1, "pop"), (1, 3.4, "pop"), (1, 6.0, "pop"), (1, 8.6, "pop")]),

    # ------------------------------------------------------------- BÖLÜM 8
    dict(id="ch8", vis="chapter", music="sad", amb="none", lines=[], dur=3.2,
         chapter=("BÖLÜM 8", "47 RONİN"), sfx=[(-1, 0.1, "gong")]),
    dict(id="ako", vis="ako_incident", music="tense_soft", amb="none", lines=[
        "Ama bir ronin hikâyesi var ki, Japonya onu hiç unutmadı. 1701 yılında Ako bölgesinin lordu Asano, Şogun'un sarayında, kendisini aşağılayan Kira adında bir yetkiliye kılıç çekti.",
        "Sarayda kılıç çekmek kesinlikle yasaktı. Asano'ya aynı gün, seppuku denen onurlu ölüm cezası verildi.",
    ], sfx=[(0, 7.8, "shing")]),
    dict(id="wait", vis="waiting", music="sad", amb="rain", lines=[
        "Asano'nun samurayları bir anda ronin oldu. Ama içlerinden kırk yedisi, efendilerinin intikamını almaya yemin etti.",
        "Şüphe çekmemek için yaklaşık iki yıl beklediler. Bazıları sarhoş ve işe yaramaz biri gibi davrandı. Bazıları ailesinden ayrıldı.",
    ]),
    dict(id="raid", vis="snow_raid", music="battle_soft", amb="snow", lines=[
        "Ve 1703 yılının karlı bir kış gecesinde, kırk yedi ronin Kira'nın konağına baskın yaptı ve intikamlarını aldı.",
        "Ardından teslim oldular. Şogunluk, aralarından kırk altısına seppuku cezası verdi.",
    ], sfx=[(0, 2.5, "drum"), (0, 3.5, "battle_cry")]),
    dict(id="sengakuji", vis="sengakuji", music="sad", amb="birds", lines=[
        "Bugün bu ronin'lerin mezarları Tokyo'daki Sengakuji tapınağında yan yana duruyor. Ve her yıl binlerce insan, sadakatin bu efsanevi hikâyesini anmak için orayı ziyaret ediyor.",
    ], sfx=[(0, 0.3, "bell")]),

    # ------------------------------------------------------------------ KAPANIŞ
    dict(id="outro", vis="outro", music="ending", amb="wind", lines=[
        "Yani Samuray Japonya'sında bir ronin olmak; bir yanda özgürlük, diğer yanda yoksulluk demekti. Kılıcın vardı ama efendin yoktu. Onurun vardı ama karnın tok değildi.",
        "Sen olsaydın ne yapardın? Kılıcını bırakıp yeni bir hayata mı başlardın, yoksa Musashi gibi yollara mı düşerdin? Yorumlarda yaz.",
        "Videoyu beğendiysen beğenmeyi ve abone olmayı unutma. Bir sonraki zaman kırığında görüşmek üzere.",
    ]),
    dict(id="endcard", vis="endcard", music="ending", amb="none", lines=[], dur=6.0,
         sfx=[(-1, 0.2, "bell")]),
]

# ----------------------------------------------------------------------------
# TTS için telaffuz düzeltmeleri (ekrandaki yazım -> seslendirme yazımı)
# ----------------------------------------------------------------------------
PRONOUNCE = [
    ("Ieyasu", "İyeyasu"),
    ("Tokugawa", "Tokugava"),
    ("Musashi", "Musaşi"),
    ("Shosetsu", "Şosetsu"),
    ("daimyo", "daymyo"),
    ("wakizashi", "vakizaşi"),
    ("daisho", "daişo"),
    ("yojimbo", "yocimbo"),
    ("Sengakuji", "Sengakuci"),
    ("musha shugyo", "muşa şugyo"),
    ("Kojiro", "Kociro"),
    ("Hideyori", "Hideyori"),
    ("Şogun'un", "Şogunun"),
    ("ronin'", "ronin"),
]

_ONES = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_TENS = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def _num_tr(n):
    if n == 0:
        return "sıfır"
    parts = []
    if n >= 1_000_000:
        parts.append(_num_tr(n // 1_000_000) + " milyon")
        n %= 1_000_000
    if n >= 1000:
        k = n // 1000
        parts.append("bin" if k == 1 else _num_tr(k) + " bin")
        n %= 1000
    if n >= 100:
        h = n // 100
        parts.append("yüz" if h == 1 else _ONES[h] + " yüz")
        n %= 100
    if n >= 10:
        parts.append(_TENS[n // 10])
        n %= 10
    if n:
        parts.append(_ONES[n])
    return " ".join(parts)


def tts_text(s):
    import re
    for a, b in PRONOUNCE:
        s = s.replace(a, b)
    s = re.sub(r"\d+", lambda m: _num_tr(int(m.group())), s)
    s = s.replace("'", "").replace("’", "")
    s = s.replace("...", ",")
    return s


if __name__ == "__main__":
    n = 0
    for sc in SCENES:
        for ln in sc["lines"]:
            n += len(ln.split())
            print(tts_text(ln))
    print("kelime:", n)

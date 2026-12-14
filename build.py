"""Writes index.html (Turkish) and en/index.html from the texts below."""
import os
from html import escape as e
MAIL='cmatechnology47@gmail.com'
POLICY='https://maliatli.github.io/ezangah-web/'
T={
'tr':dict(root='',other='en/',olabel='English',olang='en',policy='tr/gizlilik.html',title='CMA Technology',
 desc='CMA Technology mobil uygulamalar geliştirir. İlk uygulaması Ezangâh: namaz vakitleri, kıble ve namaz takibi.',
 nav=['Ezangâh','İletişim'],h1='Günlük hayatı kolaylaştıran mobil uygulamalar geliştiriyoruz',
 p='İlk uygulamamız Ezangâh, namaz vakitlerini sade bir ekranda gösterir. Android sürümünü Google Play için hazırlıyoruz.',
 btn='Ezangâh’ı tanıyın',h2='Ezangâh',sub='Namaz vakitleri, kıble ve namaz takibi',
 lead='Vakte ne kadar kaldığını, kıblenin yönünü ve hangi namazları kıldığınızı tek uygulamada görürsünüz. Türkçe ve İngilizce çalışır, vakitler bir kez indikten sonra internet olmadan da görünür.',
 shots=[('qibla','Kıble pusulası','Ne kadar döneceğinizi söyler, kıbleye dönünce titreşir.'),('stats','Namaz takibi','Kıldığınız vakitleri işaretlersiniz, ayın tamamını takvimde görürsünüz.'),('ram','Ramazan','İftara ve sahura geri sayım, imsakiye ve oruç takibi.')],
 note='Ekranlardaki kayıtlar örnektir. Türkiye’deki vakitler Diyanet İşleri Başkanlığı’nın yayımladığı tablolardan gelir. Ezangâh’ın Başkanlık ile bir bağlantısı yoktur.',
 alt='Ezangâh ana ekranı: akşam vaktine geri sayım ve günün vakitleri',
 how='Ezangâh’ta nelere dikkat ettik',
 rules=[('Reklam yok','Ekranda yalnızca aradığınız bilgi durur.'),('Hesap gerekmez','Uygulamayı açar, yerinizi seçer, kullanmaya başlarsınız.'),('Kayıtlarınız bize gelmez','Namaz kayıtlarınız ve ayarlarınız telefonunuzda tutulur. Hangi servise ne gittiği gizlilik politikasında tek tek yazar.')],
 ch='Bize yazın',cp='Soru, öneri ve hata bildirimleri için e-posta adresimiz:',plabel='Ezangâh gizlilik politikası'),
'en':dict(root='../',other='../',olabel='Türkçe',olang='tr',policy='en/privacy.html',title='CMA Technology',
 desc='CMA Technology develops mobile apps. Its first app is Ezangâh: prayer times, Qibla and prayer tracking.',
 nav=['Ezangâh','Contact'],h1='We develop mobile apps that make everyday life easier',
 p='Our first app, Ezangâh, shows prayer times on one clear screen. We are preparing the Android version for Google Play.',
 btn='See Ezangâh',h2='Ezangâh',sub='Prayer times, Qibla and prayer tracking',
 lead='See how long is left until the next prayer, which way the Qibla is and which prayers you have prayed, all in one app. It works in English and Turkish, and prayer times stay available offline once downloaded.',
 shots=[('qibla','Qibla compass','Tells you how far to turn and vibrates when you face the Qibla.'),('stats','Prayer tracking','Mark the prayers you have prayed and see the whole month on a calendar.'),('ram','Ramadan','Countdowns to iftar and suhoor, a timetable and a fasting tracker.')],
 note='The records on these screens are examples. Times in Türkiye come from the tables published by Diyanet, the Presidency of Religious Affairs. Ezangâh is not affiliated with Diyanet.',
 alt='Ezangâh home screen: countdown to Maghrib and the prayer times of the day',
 how='What we cared about in Ezangâh',
 rules=[('No ads','The screen holds only what you came to see.'),('No account','Open the app, choose your place and start using it.'),('Your records do not come to us','Your prayer records and settings are kept on your phone. The privacy policy lists what each service receives.')],
 ch='Write to us',cp='For questions, ideas and bug reports, our email address is:',plabel='Ezangâh privacy policy'),
}
TOWN='<svg class="town" viewBox="0 0 1440 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 220V150h90v-26h110v40h70V70l9-34 9 34v84h26c0-52 34-84 78-96V40h4v18c44 12 78 44 78 96h26V70l9-34 9 34v94h90v-30h120v22h110v-34h96v28h70c0-34 22-54 50-62v-14h4v14c28 8 50 28 50 62h22V84l7-28 7 28v80h96v-40h130v26h112v-18h78v88z"/></svg>'
for l,t in T.items():
    r=t['root']
    img=lambda n,alt,lazy=True:f'<div class="phone"><img src="{r}img/{l}-{n}.webp" width="600" height="1194" alt="{e(alt)}"{" loading=lazy" if lazy else ""}></div>'
    page=f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="theme-color" content="#232858">
<link rel="icon" href="{r}favicon.ico" sizes="32x32">
<link rel="icon" href="{r}icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="alternate" hreflang="{t['olang']}" href="{t['other']}">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="sky">
<header class="in bar"><img class="logo" src="{r}logo.svg" width="860" height="244" alt="CMA Technology">
<nav><a href="#ezangah">{t['nav'][0]}</a><a href="#contact">{t['nav'][1]}</a><a href="{t['other']}" lang="{t['olang']}">{t['olabel']}</a></nav></header>
{TOWN}
<div class="in hero">
<div class="say"><h1>{e(t['h1'])}</h1><p>{e(t['p'])}</p><a class="btn" href="#ezangah">{e(t['btn'])}</a></div>
{img('home',t['alt'],False)}
</div>
</div>
<main>
<section class="band" id="ezangah"><div class="in">
<div class="app"><img src="{r}img/ezangah.png" width="96" height="96" alt=""><div><h2>{t['h2']}</h2><p>{e(t['sub'])}</p></div></div>
<p class="lead">{e(t['lead'])}</p>
<div class="shots">
{chr(10).join(f'<figure>{img(n,h)}<figcaption><h3>{e(h)}</h3><p>{e(p)}</p></figcaption></figure>' for n,h,p in t['shots'])}
</div>
<p class="note">{e(t['note'])}</p>
</div></section>
<section class="band how"><div class="in"><h2>{e(t['how'])}</h2>
<dl>{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in t['rules'])}</dl></div></section>
<section class="band" id="contact"><div class="in"><h2>{e(t['ch'])}</h2><p class="lead">{e(t['cp'])}</p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></div></section>
</main>
<footer><div class="in"><span>© 2026 CMA Technology</span><a href="{POLICY}{t['policy']}">{e(t['plabel'])}</a></div></footer>
</body>
</html>
'''
    p='index.html' if l=='tr' else 'en/index.html'
    os.makedirs('en',exist_ok=True); open(p,'w').write(page)

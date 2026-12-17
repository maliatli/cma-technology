"""Writes index.html (Turkish) and <lang>/index.html for the other ten languages.

Store texts and pictures come from content.json and img/ (see sync.py); the site's own words are in U below.
"""
import json, os
from html import escape as e

MAIL = 'cmatechnology47@gmail.com'
SITE = 'https://maliatli.github.io/cma-technology/'
POLICY = 'https://maliatli.github.io/ezangah-web/'
C = json.load(open('content.json', encoding='utf-8'))
LANGS = list(C)  # tr first: it lives at the root
RTL = {'ar', 'ur'}
NAMES = dict(tr='Türkçe', en='English', ar='العربية', bn='বাংলা', de='Deutsch', fr='Français',
             id='Bahasa Indonesia', ms='Bahasa Melayu', ru='Русский', ur='اردو', uz='Oʻzbekcha')

# The site's own words. st/ss: the app's title and subtitle of the salah guide; sb: its bullets.
U = {
'tr': dict(nav=['Özellikler', 'Video', 'İletişim'], eyebrow='CMA Technology’nin ilk uygulaması',
  watch='Tanıtım videosunu izle', soon='Yakında Google Play’de', langs='11 dil',
  fh='Ezangâh’ta neler var?', new='Yeni', st='Namaz nasıl kılınır', ss='Adım adım, hareketli anlatım',
  sb=['Beş vakit namaz ve vitir, rekat rekat', 'Hanefî ve Şafiî mezhebine göre; erkek ve kadın için ayrı anlatım',
      'Her adımda okunanların Arapçası, okunuşu ve anlamı'],
  vh='Ezangâh’ı yarım dakikada tanıyın', play='Videoyu oynat', yt='Video, oynattığınızda YouTube’dan yüklenir.',
  note='Ekranlardaki kayıtlar örnektir. Türkiye’deki vakitler Diyanet İşleri Başkanlığı’nın yayımladığı tablolardan gelir. Ezangâh’ın Başkanlık ile bir bağlantısı yoktur.',
  ch='Bize yazın', cp='Soru, öneri ve hata bildirimleri için e-posta adresimiz:', policy='Ezangâh gizlilik politikası',
  about='CMA Technology günlük hayatı kolaylaştıran mobil uygulamalar geliştirir.', lang='Dil'),
'en': dict(nav=['Features', 'Video', 'Contact'], eyebrow='The first app from CMA Technology',
  watch='Watch the promo video', soon='Coming soon to Google Play', langs='11 languages',
  fh='What’s inside Ezangâh', new='New', st='How to pray', ss='Step by step, animated',
  sb=['The five daily prayers and Witr, rak’ah by rak’ah', 'Hanafi and Shafi’i, with separate guidance for men and women',
      'The Arabic, transliteration and meaning of what is recited at each step'],
  vh='Ezangâh in half a minute', play='Play the video', yt='The video loads from YouTube when you play it.',
  note=None, ch='Write to us', cp='For questions, ideas and bug reports, our email address is:',
  policy='Ezangâh privacy policy', about='CMA Technology develops mobile apps that make everyday life easier.',
  lang='Language'),
'ar': dict(nav=['الميزات', 'الفيديو', 'تواصل معنا'], eyebrow='أول تطبيق من CMA Technology',
  watch='شاهد الفيديو التعريفي', soon='قريبًا على Google Play', langs='11 لغة',
  fh='ماذا يقدّم Ezangâh؟', new='جديد', st='كيفية الصلاة', ss='خطوة بخطوة، بالحركة',
  sb=['الصلوات الخمس والوتر، ركعةً ركعة', 'على المذهبين الحنفي والشافعي، مع شرح خاص بالرجال وآخر بالنساء',
      'في كل خطوة: ما يُقرأ بالعربية مع النطق اللاتيني والمعنى'],
  vh='تعرّف على Ezangâh في نصف دقيقة', play='تشغيل الفيديو', yt='يُحمَّل الفيديو من YouTube عند تشغيله.',
  note=None, ch='راسلنا', cp='للأسئلة والاقتراحات والإبلاغ عن الأخطاء، هذا بريدنا الإلكتروني:',
  policy='سياسة خصوصية Ezangâh (بالإنجليزية)', about='تطوّر CMA Technology تطبيقات للهاتف تيسّر الحياة اليومية.',
  lang='اللغة'),
'bn': dict(nav=['বৈশিষ্ট্য', 'ভিডিও', 'যোগাযোগ'], eyebrow='CMA Technology-র প্রথম অ্যাপ',
  watch='পরিচিতি ভিডিও দেখুন', soon='শিগগিরই Google Play-তে', langs='১১টি ভাষা',
  fh='Ezangâh-এ যা আছে', new='নতুন', st='নামাজ কীভাবে পড়বেন', ss='ধাপে ধাপে, অ্যানিমেশনসহ',
  sb=['পাঁচ ওয়াক্ত নামাজ ও বিতর, রাকাত ধরে ধরে', 'হানাফি ও শাফেয়ি মাজহাব অনুযায়ী; পুরুষ ও নারীর জন্য আলাদা বর্ণনা',
      'প্রতিটি ধাপে যা পড়া হয় তার আরবি, উচ্চারণ ও অর্থ'],
  vh='আধা মিনিটে Ezangâh', play='ভিডিও চালান', yt='চালালে ভিডিওটি YouTube থেকে লোড হয়।',
  note=None, ch='আমাদের লিখুন', cp='প্রশ্ন, পরামর্শ ও ত্রুটি জানাতে আমাদের ইমেইল:',
  policy='Ezangâh গোপনীয়তা নীতি (ইংরেজি)', about='CMA Technology দৈনন্দিন জীবন সহজ করার মোবাইল অ্যাপ তৈরি করে।',
  lang='ভাষা'),
'de': dict(nav=['Funktionen', 'Video', 'Kontakt'], eyebrow='Die erste App von CMA Technology',
  watch='Video ansehen', soon='Bald bei Google Play', langs='11 Sprachen',
  fh='Das bietet Ezangâh', new='Neu', st='Wie man betet', ss='Schritt für Schritt, animiert',
  sb=['Die fünf täglichen Gebete und Witr, Rak’a für Rak’a', 'Nach hanafitischer und schafiitischer Rechtsschule, getrennt für Männer und Frauen',
      'Bei jedem Schritt das Rezitierte auf Arabisch, in Umschrift und mit Bedeutung'],
  vh='Ezangâh in einer halben Minute', play='Video abspielen', yt='Das Video wird beim Abspielen von YouTube geladen.',
  note=None, ch='Schreiben Sie uns', cp='Für Fragen, Ideen und Fehlermeldungen erreichen Sie uns unter:',
  policy='Datenschutzerklärung von Ezangâh (Englisch)', about='CMA Technology entwickelt mobile Apps, die den Alltag erleichtern.',
  lang='Sprache'),
'fr': dict(nav=['Fonctions', 'Vidéo', 'Contact'], eyebrow='La première application de CMA Technology',
  watch='Voir la vidéo', soon='Bientôt sur Google Play', langs='11 langues',
  fh='Ce que propose Ezangâh', new='Nouveau', st='Comment prier', ss='Pas à pas, en animation',
  sb=['Les cinq prières quotidiennes et le witr, rak’a par rak’a', 'Selon les écoles hanafite et chaféite, avec des explications pour les hommes et pour les femmes',
      'À chaque étape, le texte arabe, la translittération et le sens de ce qui est récité'],
  vh='Ezangâh en trente secondes', play='Lire la vidéo', yt='La vidéo est chargée depuis YouTube quand vous la lancez.',
  note=None, ch='Écrivez-nous', cp='Pour vos questions, idées et signalements de bugs, notre adresse :',
  policy='Politique de confidentialité d’Ezangâh (en anglais)', about='CMA Technology développe des applications mobiles qui facilitent le quotidien.',
  lang='Langue'),
'id': dict(nav=['Fitur', 'Video', 'Kontak'], eyebrow='Aplikasi pertama dari CMA Technology',
  watch='Tonton video', soon='Segera di Google Play', langs='11 bahasa',
  fh='Isi Ezangâh', new='Baru', st='Tata cara salat', ss='Langkah demi langkah, beranimasi',
  sb=['Lima sholat wajib dan witir, rakaat demi rakaat', 'Menurut mazhab Hanafi dan Syafi’i, dengan panduan terpisah untuk pria dan wanita',
      'Di setiap langkah: bacaan Arab, transliterasi, dan artinya'],
  vh='Kenali Ezangâh dalam setengah menit', play='Putar video', yt='Video dimuat dari YouTube saat diputar.',
  note=None, ch='Hubungi kami', cp='Untuk pertanyaan, saran, dan laporan bug, alamat email kami:',
  policy='Kebijakan privasi Ezangâh (bahasa Inggris)', about='CMA Technology mengembangkan aplikasi seluler yang memudahkan kehidupan sehari-hari.',
  lang='Bahasa'),
'ms': dict(nav=['Ciri', 'Video', 'Hubungi'], eyebrow='Aplikasi pertama daripada CMA Technology',
  watch='Tonton video', soon='Akan datang ke Google Play', langs='11 bahasa',
  fh='Apa ada dalam Ezangâh', new='Baharu', st='Cara solat', ss='Langkah demi langkah, beranimasi',
  sb=['Solat fardu lima waktu dan witir, rakaat demi rakaat', 'Mengikut mazhab Hanafi dan Syafie, dengan panduan berasingan untuk lelaki dan wanita',
      'Pada setiap langkah: bacaan Arab, rumi dan maknanya'],
  vh='Kenali Ezangâh dalam setengah minit', play='Main video', yt='Video dimuatkan dari YouTube apabila dimainkan.',
  note=None, ch='Hubungi kami', cp='Untuk soalan, cadangan dan laporan pepijat, alamat e-mel kami:',
  policy='Dasar privasi Ezangâh (bahasa Inggeris)', about='CMA Technology membangunkan aplikasi mudah alih yang memudahkan kehidupan seharian.',
  lang='Bahasa'),
'ru': dict(nav=['Возможности', 'Видео', 'Контакты'], eyebrow='Первое приложение CMA Technology',
  watch='Смотреть видео', soon='Скоро в Google Play', langs='11 языков',
  fh='Что есть в Ezangâh', new='Новое', st='Как совершать намаз', ss='Шаг за шагом, с анимацией',
  sb=['Пять обязательных намазов и витр, ракаат за ракаатом', 'По ханафитскому и шафиитскому мазхабам, отдельно для мужчин и женщин',
      'На каждом шаге — арабский текст, транскрипция и смысл читаемого'],
  vh='Ezangâh за полминуты', play='Смотреть видео', yt='Видео загружается с YouTube, когда вы его запускаете.',
  note=None, ch='Напишите нам', cp='Вопросы, идеи и сообщения об ошибках присылайте на адрес:',
  policy='Политика конфиденциальности Ezangâh (на английском)', about='CMA Technology создаёт мобильные приложения, которые упрощают повседневную жизнь.',
  lang='Язык'),
'ur': dict(nav=['خصوصیات', 'ویڈیو', 'رابطہ'], eyebrow='CMA Technology کی پہلی ایپ',
  watch='تعارفی ویڈیو دیکھیں', soon='جلد Google Play پر', langs='11 زبانیں',
  fh='Ezangâh میں کیا ہے', new='نیا', st='نماز کا طریقہ', ss='قدم بہ قدم، متحرک',
  sb=['پانچوں فرض نمازیں اور وتر، رکعت بہ رکعت', 'حنفی اور شافعی مسلک کے مطابق، مردوں اور عورتوں کے لیے الگ الگ',
      'ہر قدم پر پڑھی جانے والی چیز کا عربی متن، تلفظ اور معنی'],
  vh='آدھے منٹ میں Ezangâh', play='ویڈیو چلائیں', yt='چلانے پر ویڈیو YouTube سے لوڈ ہوتی ہے۔',
  note=None, ch='ہمیں لکھیں', cp='سوالات، تجاویز اور خرابیوں کی اطلاع کے لیے ہمارا ای میل:',
  policy='Ezangâh کی رازداری کی پالیسی (انگریزی)', about='CMA Technology روزمرہ زندگی آسان بنانے والی موبائل ایپس بناتی ہے۔',
  lang='زبان'),
'uz': dict(nav=['Imkoniyatlar', 'Video', 'Aloqa'], eyebrow='CMA Technology’ning birinchi ilovasi',
  watch='Videoni koʻring', soon='Tez orada Google Play’da', langs='11 til',
  fh='Ezangâh’da nimalar bor', new='Yangi', st='Namoz qanday oʻqiladi', ss='Bosqichma-bosqich, animatsiya bilan',
  sb=['Besh vaqt farz namozi va vitr, rakatma-rakat', 'Hanafiy va Shofeiy mazhabiga koʻra, erkaklar va ayollar uchun alohida',
      'Har bir qadamda oʻqiladigan duolarning arabcha matni, oʻqilishi va maʼnosi'],
  vh='Ezangâh yarim daqiqada', play='Videoni ijro etish', yt='',
  note=None, ch='Bizga yozing', cp='Savol, taklif va xatolar haqida xabar berish uchun elektron pochtamiz:',
  policy='Ezangâh maxfiylik siyosati (ingliz tilida)', about='CMA Technology kundalik hayotni osonlashtiradigan mobil ilovalar yaratadi.',
  lang='Til'),
}

TOWN = '<svg class="town" viewBox="0 0 1440 220" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path d="M0 220V150h90v-26h110v40h70V70l9-34 9 34v84h26c0-52 34-84 78-96V40h4v18c44 12 78 44 78 96h26V70l9-34 9 34v94h90v-30h120v22h110v-34h96v28h70c0-34 22-54 50-62v-14h4v14c28 8 50 28 50 62h22V84l7-28 7 28v80h96v-40h130v26h112v-18h78v88z"/></svg>'
PLAY = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
GLOBE = ('<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')
STORE = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.8v18.4L14.6 12zM16.2 13.6l-9.3 7.5 11.2-6.4zM16.2 10.4 6.9 2.9l11.2 6.4zM19.6 10.3 17.5 12l2.1 1.7 1.6-.9c.7-.4.7-1.4 0-1.8z"/></svg>'

# Feature rows: copy.dart shot, description section index (None: the salah guide), pictures.
ROWS = [('alerts', 0, ['alerts']), ('salah', None, ['salah']), ('glance', 1, ['widget', 'panel']),
        ('quran', 2, ['quran']), ('qibla', 3, ['qibla']), ('ram', 4, ['ram']), ('stats', 5, ['stats', 'qada', 'dhikr'])]
SCRIPT = '''<script>
document.querySelectorAll('button[data-yt]').forEach(b=>b.addEventListener('click',()=>{
const f=document.createElement('iframe');f.className='player';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';
f.title=b.getAttribute('aria-label');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.yt+'?autoplay=1&rel=0';b.replaceWith(f)}));
document.addEventListener('click',ev=>{const d=document.querySelector('details.langs[open]');if(d&&!d.contains(ev.target))d.open=false});
</script>'''


def path(l):
    return '' if l == 'tr' else f'{l}/'


for l in LANGS:
    c, u, cp, sec = C[l], U[l], C[l]['copy'], C[l]['sections']
    r = '' if l == 'tr' else '../'
    one = lambda s: s.replace('\n', ' ')

    def phone(n, alt, lazy=True):
        return (f'<div class="phone"><img src="{r}img/{l}/{n}.webp" width="600" height="1230" alt="{e(alt)}"'
                f'{" loading=lazy" if lazy else ""}></div>')

    rows = []
    for i, (k, s, pics) in enumerate(ROWS):
        if s is None:
            head, title, sub, items = f'<span class="new">{e(u["new"])}</span>', u['st'], u['ss'], u['sb']
        else:
            head = f'<span class="eyebrow">{e(sec[s]["head"])}</span>'
            title, sub, items = one(cp[k][0]), cp[k][1], sec[s]['items']
        rows.append(f'<article class="feat{" flip" if i % 2 else ""}">\n<div class="txt">{head}<h3>{e(title)}</h3>'
                    f'<p class="sub">{e(sub)}</p>\n<ul>{"".join(f"<li>{e(x)}</li>" for x in items)}</ul></div>\n'
                    f'<div class="phones n{len(pics)}">{"".join(phone(p, title) for p in pics)}</div>\n</article>')
    privacy = sec[6]
    note = u['note'] or (c['intro'][1] if len(c['intro']) > 1 else '')
    if c['youtube']:
        player = (f'<button class="player" type="button" data-yt="{c["youtube"]}" aria-label="{e(u["play"])}">'
                  f'<img src="{r}img/{l}/video.webp" width="1280" height="720" alt="" loading="lazy">'
                  f'<span class="pbtn">{PLAY}</span></button><p class="small">{e(u["yt"])}</p>')
    else:  # served from this site
        player = (f'<video class="player" controls preload="none" poster="{r}img/{l}/video.webp" width="1280" '
                  f'height="720"><source src="{r}img/{l}/promo.mp4" type="video/mp4"></video>')
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{path(x)}">' for x in LANGS)
    menu = ''.join(f'<li><a href="{r}{path(x)}" lang="{x}"{" aria-current=page" if x == l else ""}>{NAMES[x]}</a></li>'
                   for x in LANGS)
    chips = [x.strip() for x in cp['line'][1].split('·')] + [u['langs']]
    policy = POLICY + ('tr/gizlilik.html' if l == 'tr' else 'en/privacy.html')
    page = f'''<!DOCTYPE html>
<html lang="{l}" dir="{'rtl' if l in RTL else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['title'])} · CMA Technology</title>
<meta name="description" content="{e(c['short'])}">
<meta name="theme-color" content="#232858">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['short'])}">
<meta property="og:image" content="{SITE}img/{l}/video.webp">
<link rel="canonical" href="{SITE}{path(l)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE}en/">
<link rel="icon" href="{r}favicon.ico" sizes="32x32">
<link rel="icon" href="{r}icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="sky">
<header class="in bar"><a class="home" href="{r}{path(l)}"><img class="logo" src="{r}logo.svg" width="860" height="244" alt="CMA Technology"></a>
<nav><a href="#features">{e(u['nav'][0])}</a><a href="#video">{e(u['nav'][1])}</a><a href="#contact">{e(u['nav'][2])}</a></nav>
<details class="langs"><summary aria-label="{e(u['lang'])}">{GLOBE}<span>{NAMES[l]}</span></summary><ul>{menu}</ul></details></header>
{TOWN}
<div class="in hero">
<div class="say">
<p class="eyebrow">{e(u['eyebrow'])}</p>
<div class="app"><img src="{r}img/ezangah.png" width="96" height="96" alt=""><div><h1>Ezangâh</h1><p>{e(c['title'].split(':', 1)[-1].strip())}</p></div></div>
<p class="intro">{e(c['intro'][0])}</p>
<ul class="chips">{''.join(f'<li>{e(x)}</li>' for x in chips)}</ul>
<div class="cta"><a class="btn" href="#video">{PLAY}{e(u['watch'])}</a><span class="soon">{STORE}{e(u['soon'])}</span></div>
</div>
{phone('home', one(cp['home'][0]), False)}
</div>
</div>
<main>
<section class="band" id="features"><div class="in">
<h2>{e(u['fh'])}</h2><p class="lead">{e(c['short'])}</p>
{chr(10).join(rows)}
<p class="note">{e(note)}</p>
</div></section>
<section class="band dark" id="video"><div class="in"><h2>{e(u['vh'])}</h2>{player}</div></section>
<section class="band how"><div class="in"><div><span class="eyebrow">{e(privacy['head'])}</span><h2>{e(cp['line'][1])}</h2></div>
<ul>{''.join(f'<li>{e(x)}</li>' for x in privacy['items'])}</ul></div></section>
<section class="band" id="contact"><div class="in"><h2>{e(u['ch'])}</h2><p class="lead">{e(u['cp'])}</p><a class="mail" href="mailto:{MAIL}">{MAIL}</a></div></section>
</main>
<footer><div class="in"><span>© 2026 CMA Technology · {e(u['about'])}</span><a href="{policy}">{e(u['policy'])}</a></div></footer>
{SCRIPT}
</body>
</html>
'''
    out = 'index.html' if l == 'tr' else f'{l}/index.html'
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
print('ok:', ' '.join(LANGS))

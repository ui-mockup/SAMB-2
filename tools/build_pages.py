#!/usr/bin/env python3
"""Generate the SAMB v1-1 inner pages, reusing the top bar, menu and footer from index.html.

How to use:
  1. Edit the menu / top bar / footer in index.html only.
  2. Run:  python3 tools/build_pages.py   (from the v1-1 folder, or from anywhere)
  3. All 8 inner pages are rebuilt with the new menu.

Page content (text, tables, people) lives further down in this file, one build(...) per page.
Do not edit the generated .html pages directly: the next run overwrites them.
"""
import json, os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx = open(ROOT + '/index.html', encoding='utf-8').read()

head_end = idx.index('</head>')
chrome_top = idx[idx.index('<a class="skip"'):idx.index('<main id="kandungan">')]
chrome_bottom = idx[idx.index('</main>') + len('</main>'):idx.index('<script src="assets/js/main.js"')]
head = idx[:head_end]

ICON = {
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'build': '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-5h6v5M9 11h.01M15 11h.01"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v5h1"/>',
 'warn': '<path d="M12 3l10 18H2z"/><path d="M12 10v4M12 17h.01"/>',
 'home': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 'factory': '<path d="M3 21V10l6 4V10l6 4V6l6-3v18z"/>',
 'counter': '<path d="M3 9l1-5h16l1 5M3 9h18v3a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0zM5 12v9h14v-9"/>',
 'agent': '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h6"/>',
 'online': '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
 'kiosk': '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M9 6h6v5H9zM9 15h6"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'cheque': '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 14h6M15 11h3"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'wa': '<path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.6A8.4 8.4 0 1 1 21 11.5z"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'doc': '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h5"/>',
 'zoom': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5M8 11h6M11 8v6"/>',
}
def svg(k): return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICON[k]

SIDES = {
 'korporat': ('sideCorp', 'Korporat', [
    ('latar-belakang.html', 'sBackground', 'Latar Belakang SAMB'),
    ('visi-misi.html', 'sVision', 'Visi & Misi'),
    ('carta-organisasi.html', 'sOrg', 'Carta Organisasi'),
    ('pengurusan.html', 'sMgmt', 'Pengurusan SAMB')]),
 'perkhidmatan': ('sideSvc', 'Perkhidmatan', [
    ('permohonan-bekalan-air-baru.html', 'sNewSupply', 'Permohonan Bekalan Air Baru'),
    ('pembayaran-bil.html', 'sPayBill', 'Pembayaran Bil'),
    ('kadar-tarif.html', 'sTariff', 'Kadar Tarif Air Negeri Melaka')]),
 'hubungi': ('sideContact', 'Hubungi', [
    ('hubungi-kami.html', 'contactTitle', 'Hubungi Kami'),
    ('pembayaran-bil.html', 'sPayBill', 'Pembayaran Bil'),
    ('permohonan-bekalan-air-baru.html', 'sNewSupply', 'Permohonan Bekalan Air Baru')]),
}
PARENT = {'korporat': ('sub-korporat', 'mCorporate', 'Korporat'),
          'perkhidmatan': ('sub-perkhidmatan', 'mServices', 'Perkhidmatan'),
          'hubungi': (None, 'mContact', 'Hubungi')}

def build(slug, title_key, title, lead_key, lead, section, body, en, hero='assets/img/site/aerial.jpg'):
    top = chrome_top
    # current-page state in the main menu: parent item instead of "Utama"
    top = top.replace('class="nav__link is-current" href="index.html" aria-current="page"', 'class="nav__link" href="index.html"')
    pid, pkey, plabel = PARENT[section]
    if pid:
        top = top.replace('<button type="button" class="nav__link" aria-expanded="false" aria-controls="%s">' % pid,
                          '<button type="button" class="nav__link is-current" aria-expanded="false" aria-controls="%s">' % pid)
    else:
        top = top.replace('<a class="nav__link" href="hubungi-kami.html"', '<a class="nav__link is-current" href="hubungi-kami.html" aria-current="page"')
    # mark the submenu link for this page
    top = top.replace('href="%s"><b' % slug, 'href="%s" aria-current="page"><b' % slug)
    top = top.replace('href="%s" data-i18n' % slug, 'href="%s" aria-current="page" data-i18n' % slug)

    skey, slabel, links = SIDES[section]
    side_links = ''.join('\n            <li><a href="%s"%s data-i18n="%s">%s</a></li>' % (h, ' aria-current="page"' if h == slug else '', k, t) for h, k, t in links)
    crumb_mid = '' if not pid else '\n          <li><span data-i18n="%s">%s</span></li>' % (pkey, plabel)
    page = head.replace('<title>Utama | Syarikat Air Melaka Berhad (SAMB)</title>', '<title>%s | Syarikat Air Melaka Berhad (SAMB)</title>' % title)
    page += '''<script>window.PAGE_EN = %s;</script>
</head>
<body>
%s<main id="kandungan">

<!-- =================== PAGE HERO =================== -->
<section class="page-hero" aria-labelledby="page-title">
  <div class="page-hero__bg" style="background-image:url('%s')" data-a11y-bg></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Laluan halaman" data-i18n-aria="crumbs">
      <ol>
        <li><a href="index.html" data-i18n="mHome">Utama</a></li>%s
        <li><span aria-current="page" data-i18n="%s">%s</span></li>
      </ol>
    </nav>
    <h1 id="page-title" data-i18n="%s">%s</h1>
    <p class="page-hero__lead" data-i18n="%s">%s</p>
  </div>
  <svg class="hero__wave" viewBox="0 0 2880 120" preserveAspectRatio="none" aria-hidden="true" data-a11y-decor>
    <path class="w1" d="M0 70c240 40 480 40 720 0s480-40 720 0 480 40 720 0 480-40 720 0v50H0z"/>
    <path class="w2" d="M0 85c240-30 480-30 720 0s480 30 720 0 480-30 720 0 480 30 720 0v35H0z"/>
  </svg>
</section>

<div class="wrap page">
  <aside class="side" aria-label="%s">
    <div class="side__box">
      <p class="side__title" data-i18n="%s">%s</p>
      <ul class="side__list">%s
      </ul>
    </div>
    <a class="side__help" href="tel:15800">
      <small data-i18n="hubHelp">Perlukan bantuan segera?</small>
      <b>15800</b>
      <span data-i18n="hotline">Talian Aduan 24 Jam</span>
    </a>
  </aside>

  <article class="prose">
%s
  </article>
</div>

</main>
''' % (json.dumps(en, ensure_ascii=False), top, hero, crumb_mid, title_key, title, title_key, title, lead_key, lead,
       slabel, skey, slabel, side_links, body.strip('\n'))
    page += chrome_bottom
    page += '''<script src="assets/js/main.js" defer></script>
<script src="accessibility/a11y.js" data-lang="ms" data-storage-key="samb-a11y" data-reader-hide=".side__help,.page-hero__bg" defer></script>
</body>
</html>
'''
    open('%s/%s' % (ROOT, slug), 'w', encoding='utf-8').write(page)
    print('wrote', slug)

COMMON_EN = {'sideCorp': 'Corporate', 'sideSvc': 'Services', 'sideContact': 'Contact', 'crumbs': 'Breadcrumb'}
def en(**kw):
    d = dict(COMMON_EN); d.update(kw); return d

# ---------------------------------------------------------------- Latar Belakang
build('latar-belakang.html', 'sBackground', 'Latar Belakang SAMB', 'pLeadBg',
 'Lebih lima dekad membekalkan air kepada rakyat Negeri Melaka — daripada Lembaga Air Melaka kepada Syarikat Air Melaka Berhad.',
 'korporat', '''
    <p class="lead reveal" data-i18n="bgIntro">Sejarah pengurusan bekalan air di Negeri Melaka melalui tiga fasa utama. Setiap fasa membawa perubahan struktur dan kuasa bagi memastikan rakyat menerima bekalan air yang mencukupi, berkualiti dan berterusan.</p>

    <ol class="timeline">
      <li class="reveal">
        <span class="timeline__dot">%s</span>
        <div class="timeline__card">
          <span class="timeline__years">2006 – KINI</span>
          <h3>Syarikat Air Melaka Berhad (SAMB)</h3>
          <p>Pada 1 Julai 2006, Perbadanan Air Melaka telah melalui satu transformasi iaitu dikorporatkan menjadi Syarikat Air Melaka Berhad (SAMB). Penswastaan ini diambil untuk mempertingkatkan perkhidmatan bekalan air kepada pengguna negeri ini selaras dengan aspirasi Kerajaan Persekutuan melalui penswastaan.</p>
          <p>Selepas dikorporatkan, SAMB telah diberi peranan dan bidang kuasa yang lebih luas tanpa menjejaskan segala aktiviti asal Perbadanan Air Melaka. Pengkorporatan SAMB ini adalah sebagai usaha Kerajaan Negeri bagi memantapkan pengurusan serta pengagihan bekalan air kepada rakyat negeri ini dengan fungsi, objektif, peranan dan kuasa SAMB yang lebih meluas.</p>
        </div>
      </li>
      <li class="reveal">
        <span class="timeline__dot">%s</span>
        <div class="timeline__card">
          <span class="timeline__years">1993 – 2005</span>
          <h3>Perbadanan Air Melaka (PAM)</h3>
          <p>Perubahan nama dari LAM kepada PAM telah dikuatkuasakan pada 1 September 1993. Dengan perubahan nama tersebut fungsi dan objektif Perbadanan adalah sama tetapi beberapa pindaan dan tambahan telah dibuat bagi meluaskan dan memperketatkan lagi kuasa Perbadanan.</p>
          <p>Antara objektif PAM adalah membekalkan air kepada orang ramai, industri-industri dan lain-lain di seluruh Negeri Melaka dengan memastikan kuantiti yang mencukupi, kos yang ekonomi, mutu yang baik, dan perkhidmatan yang cekap dan mesra.</p>
        </div>
      </li>
      <li class="reveal">
        <span class="timeline__dot">%s</span>
        <div class="timeline__card">
          <span class="timeline__years">1971 – 1992</span>
          <h3>Lembaga Air Melaka (LAM)</h3>
          <p>Lembaga Air Melaka (LAM) ditubuhkan pada 1 Oktober 1971. Logo pertama LAM telah mula diperkenalkan pada tahun 1972 bagi melambangkan identiti syarikat kepada pengguna. Stesen Pam Galak Tanjong Kling diperbesarkan kepada empat buah pam bagi meningkatkan mutu kualiti kepada penduduk.</p>
          <p>Di dalam melaksanakan tanggungjawab, LAM juga tidak terlepas dari dugaan dan cabaran tetapi kesemuanya dapat diatasi dengan teratur dan bijaksana. Bagaimanapun cabaran yang besar dan di luar kawalan LAM adalah dalam menghadapi keadaan cuaca yang tidak menentu kerana isu cuaca adalah fenomena alam semula jadi. Sungguhpun begitu, LAM telah mengambil langkah berterusan untuk menghadapi sebarang kemungkinan yang timbul ekoran dari faktor cuaca.</p>
        </div>
      </li>
    </ol>

    <div class="page-cta reveal">
      <div><b data-i18n="ctaVm">Kenali hala tuju kami</b><span data-i18n="ctaVmD">Visi dan misi yang memandu setiap titis perkhidmatan SAMB.</span></div>
      <a class="btn btn--navy" href="visi-misi.html"><span data-i18n="sVision">Visi & Misi</span> <span aria-hidden="true">→</span></a>
    </div>
''' % (svg('drop'), svg('build'), svg('flag')),
 en(pLeadBg='More than five decades supplying water to the people of Melaka — from Lembaga Air Melaka to Syarikat Air Melaka Berhad.',
    bgIntro='The history of water supply management in Melaka spans three main phases. Each phase brought structural changes to ensure people receive sufficient, quality and continuous water. (The detailed history below is in Malay.)',
    ctaVm='Discover our direction', ctaVmD='The vision and mission behind every drop of SAMB service.'))

# ---------------------------------------------------------------- Visi & Misi
build('visi-misi.html', 'sVision', 'Visi & Misi', 'pLeadVm',
 'Hala tuju dan komitmen yang menjadi teras kepada setiap perkhidmatan Syarikat Air Melaka Berhad.',
 'korporat', '''
    <div class="vm">
      <section class="vm__card vm__card--v reveal" aria-labelledby="vm-v">
        <span class="vm__label" id="vm-v" data-i18n="vmV">Visi</span>
        <blockquote lang="ms">“Sebagai pembekal air bertaraf dunia.”</blockquote>
      </section>
      <section class="vm__card vm__card--m reveal" aria-labelledby="vm-m">
        <span class="vm__label" id="vm-m" data-i18n="vmM">Misi</span>
        <blockquote lang="ms">“Kami SAMB beriltizam dalam kecemerlangan pengurusan air, demi kesejahteraan dan pembangunan sejagat.”</blockquote>
      </section>
    </div>

    <div class="page-cta reveal">
      <div><b data-i18n="ctaTeam">Pasukan di sebalik visi ini</b><span data-i18n="ctaTeamD">Kenali pengurusan tertinggi Syarikat Air Melaka Berhad.</span></div>
      <a class="btn btn--navy" href="pengurusan.html"><span data-i18n="sMgmt">Pengurusan SAMB</span> <span aria-hidden="true">→</span></a>
    </div>
''',
 en(pLeadVm='The direction and commitment at the core of every Syarikat Air Melaka Berhad service.', vmV='Vision', vmM='Mission',
    ctaTeam='The team behind this vision', ctaTeamD='Meet the senior management of Syarikat Air Melaka Berhad.'))

# ---------------------------------------------------------------- Carta Organisasi
build('carta-organisasi.html', 'sOrg', 'Carta Organisasi', 'pLeadOrg',
 'Struktur organisasi tahap utama Syarikat Air Melaka Berhad.',
 'korporat', '''
    <figure class="figure reveal">
      <a href="assets/img/site/carta-organisasi.jpg" target="_blank" rel="noopener">
        <img src="assets/img/site/carta-organisasi.jpg" alt="Carta organisasi tahap utama Syarikat Air Melaka Berhad">
        <span class="figure__zoom">%s<span data-i18n="zoom">Lihat saiz penuh</span></span>
      </a>
      <figcaption data-i18n="orgCap">Carta Organisasi Tahap Utama SAMB (Semakan 1/2026, berkuat kuasa 3 Ogos 2026). Klik untuk paparan saiz penuh.</figcaption>
    </figure>
''' % svg('zoom'),
 en(pLeadOrg='Top-level organisation structure of Syarikat Air Melaka Berhad.', zoom='View full size',
    orgCap='SAMB top-level organisation chart (Revision 1/2026, effective 3 August 2026). Click to view full size.'))

# ---------------------------------------------------------------- Pengurusan
people = [
 ('01.jpg', 'Datuk Mohd Saleh bin Jusman', 'Ketua Pegawai Eksekutif', 'saleh@samb.com.my'),
 ('02.jpg', 'Ir. Shahirwan bin Aman Shah', 'Ketua Pegawai Operasi', 'shahirwan@samb.com.my'),
 ('03.jpg', 'Pn. Hanim Ghauth', 'Ketua Pegawai Kewangan', 'hanim@samb.com.my'),
 ('04.jpg', 'Md. Mor bin Abu Kasim', 'Ketua Pegawai Teknikal', 'md.mor@samb.com.my'),
 ('05.jpg', 'Ir. Norisham bin Abdul Talib', 'Ketua Jabatan Kawal Selia Operasi', 'norisham@samb.com.my'),
 ('06.jpg', 'Ir. Mohd Azizi bin Abdullah', 'Ketua Jabatan Pengeluaran', 'azizi@samb.com.my'),
 ('07.jpg', 'Pn. Rahimah binti Mohamed Zin', 'Ketua Jabatan Pematuhan & Integriti', 'rahimah@samb.com.my'),
 ('08.jpg', 'Ir. Juliana Ashram binti Baharam', 'Ketua Jabatan Perancangan dan Pembangunan Aset Air', 'juliana@samb.com.my'),
 ('09.jpg', 'Pn. Maizatul Madehah binti Muhammad Radzi', 'Ketua Jabatan Kewangan', 'maizatul.madehah@samb.com.my'),
 ('10.jpg', 'Pn. Khairolina binti Kamat', 'Ketua Jabatan Sumber Manusia', 'khairolina@samb.com.my'),
 ('11.jpg', 'Ir. Abd. Rahim bin Mohamad Yusob', 'Ketua Jabatan Rangkaian & Operasi', 'rahim@samb.com.my'),
]
cards = ''
for i, (img, name, role, mail) in enumerate(people):
    cards += '''
      <li class="person%s reveal">
        <div class="person__img"><img src="assets/img/pengurusan/%s" alt="%s" loading="lazy"></div>
        <div class="person__body">
          <h3>%s</h3>
          <p lang="ms">%s</p>
          <a href="mailto:%s">%s</a>
        </div>
      </li>''' % (' person--lead' if i == 0 else '', img, name, name, role, mail, mail)
build('pengurusan.html', 'sMgmt', 'Pengurusan SAMB', 'pLeadMgmt',
 'Pengurusan tertinggi dan ketua-ketua jabatan Syarikat Air Melaka Berhad.',
 'korporat', '''
    <ul class="people">%s
    </ul>
''' % cards,
 en(pLeadMgmt='Senior management and heads of department of Syarikat Air Melaka Berhad. (Job titles are shown in Malay.)'))

# ---------------------------------------------------------------- Permohonan Bekalan Air Baru
deposit = [
 ('01', [('70.00', 'Rumah PPRT / flat / rumah kos rendah'),
         ('70.00', 'Banglo / rumah kampung / unit rumah pangsa / rumah teres 1 & 2 tingkat / berkembar / kuarters / kondo'),
         ('100.00', 'Rumah 2 tingkat / berbilang tingkat'),
         ('100.00', 'Dewan serbaguna / bilik gerakan / balai raya')]),
 ('02', [('200.00', 'Rumah kedai 1 tingkat'),
         ('300.00', 'Rumah kedai 2 tingkat / berbilang tingkat / kantin / bengkel'),
         ('2,000.00', 'Hotel / kilang / kondominium (master meter) / bekalan meter pukal baru')]),
 ('03', [('100.00', 'Institusi kerajaan')]),
 ('06', [('100.00', 'Rumah ibadat / kebajikan')]),
 ('12', [('750.00', 'Kios air')]),
]
rows = ''
for code, items in deposit:
    for j, (amt, kind) in enumerate(items):
        rows += '\n            <tr>%s<td>%s</td><td class="num">%s</td></tr>' % (
            '<th scope="row" rowspan="%d">%s</th>' % (len(items), code) if j == 0 else '', kind, amt)
checklist = [
 'Perjanjian Jual Beli / Kontrak Lelongan Awam / Deed of Gift', 'Cukai Pintu / Cukai Tanah / Geran Tanah', 'Kad Pengenalan pemilik bangunan',
 'Perjanjian Sewa (mesti disetem) / Surat Tawaran', 'Kad Pengenalan penyewa / pengarah', 'Daftar SSM (Borang 9, 13, 49) & cop syarikat / Perakuan Pendaftaran & cop / surat sokongan',
 'Borang SAMB 227B (Kelulusan Tukang Paip), Borang F / CFO & alamat lengkap premis baru', 'Borang permohonan memasukkan air bagi akaun tidak aktif',
 'Sijil Kematian / Sijil Kelahiran', 'Bil air lama (nombor akaun)', 'Gambar stand meter yang lengkap']
cl = ''.join('\n              <tr><th scope="row">%d</th><td>%s</td></tr>' % (i + 1, t) for i, t in enumerate(checklist))
build('permohonan-bekalan-air-baru.html', 'sNewSupply', 'Permohonan Bekalan Air Baru', 'pLeadNew',
 'Panduan memohon bekalan air bagi projek pembangunan, premis individu dan pertukaran nama pemilik.',
 'perkhidmatan', '''
    <nav class="toc reveal" aria-label="Kandungan halaman" data-i18n-aria="toc">
      <a href="#saluran" data-i18n="tocCh">e-Permohonan</a>
      <a href="#pemaju" data-i18n="tocDev">Pemaju projek</a>
      <a href="#individu" data-i18n="tocInd">Pengguna individu</a>
      <a href="#senarai-semak" data-i18n="tocList">Senarai semak</a>
      <a href="#cagaran" data-i18n="tocDep">Kadar cagaran</a>
    </nav>

    <h2 id="saluran" data-i18n="tocCh">e-Permohonan</h2>
    <p data-i18n="chIntro">Permohonan bekalan air baru dibuat secara dalam talian melalui sistem e-Permohonan SAMB.</p>
    <ul class="cards">
      <li class="card card--navy reveal"><span class="card__ico">%s</span><h3 data-i18n="chDev">Pemaju projek</h3><p data-i18n="chDevD">e-Permohonan (Agensi Perakuan) untuk projek perumahan, industri dan pembangunan.</p><p><a class="btn btn--aqua" href="#">iPerakuan <span aria-hidden="true">→</span></a></p></li>
      <li class="card reveal"><span class="card__ico">%s</span><h3 data-i18n="chUser">Pengguna</h3><p data-i18n="chUserD">Pemohon individu untuk premis kediaman atau seunit.</p></li>
      <li class="card reveal"><span class="card__ico">%s</span><h3 data-i18n="chPlumb">Tukang paip</h3><p data-i18n="chPlumbD">Tukang paip berdaftar yang mengemukakan permohonan bagi pihak pengguna.</p></li>
    </ul>

    <h2 id="pemaju" data-i18n="tocDev">Pemaju projek</h2>
    <p>Projek-projek perumahan, industri dan lain-lain jenis pembangunan komersil dan kerajaan.</p>
    <ul class="check">
      <li>Permohonan dibuat melalui Jurutera Perunding yang berdaftar dengan Suruhanjaya Perkhidmatan Air Negara (SPAN).</li>
      <li>Arkitek perlu mengemukakan permohonan bekalan air (meter).</li>
      <li>Pemohon perlu menyertakan Lesen Tukang Paip (berdaftar dengan SPAN), gambar tiang meter, serta Borang SAMB 208, SAMB 209 dan Borang Tapping.</li>
    </ul>
    <p><a class="btn btn--navy" href="assets/img/site/schematic-meter-stand.pdf" target="_blank" rel="noopener">%s <span>Schematic Drawing – Individual Meter Stand &amp; Tapping (PDF)</span></a></p>

    <h2 id="individu" data-i18n="tocInd">Pengguna individu</h2>
    <p>Kategori ini termasuk rumah kediaman atau premis seunit, kilang sebuah, kebun, rumah ibadat, balai raya, kantin, restoran, stor penyimpanan, bengkel dan lain-lain.</p>
    <div class="note note--warn reveal">%s<p>Bagi pembayaran deposit dan tandatangan dokumen perjanjian bekalan air, <strong>penama perlu hadir sendiri</strong> ke SAMB. Wakil tidak dibenarkan.</p></div>

    <h2 id="senarai-semak" data-i18n="tocList">Senarai semak</h2>
    <div class="table-wrap reveal">
      <table class="table">
        <caption>Checklist permohonan bekalan air baru / tukar nama (1 salinan setiap dokumen)</caption>
        <thead><tr><th scope="col">Bil</th><th scope="col">Perkara</th></tr></thead>
        <tbody>%s
        </tbody>
      </table>
    </div>
    <p>Bayaran yang terlibat: proses setem fi tandatangan digital <strong>RM10.00</strong>, pemasangan meter / akaun baru, cagaran air, tunggakan bil air (jika ada) dan sumbangan bagi sebuah rumah baru.</p>

    <h3>Premis lama yang masih ada bekalan air (pertukaran nama)</h3>
    <ul class="check">
      <li>Perjanjian Jual Beli atau Perjanjian Sewa Beli yang telah disetem (muka depan, muka 1 & 2, bertandatangan dan ringkasan alamat).</li>
      <li>Bil air lama.</li>
      <li>Perjanjian Jual Beli melebihi 2 tahun: sertakan cukai pintu atas nama pemilik.</li>
      <li>Sekiranya perjanjian sewa atau pemilikan atas nama syarikat, perjanjian air perlu didaftarkan atas nama syarikat.</li>
    </ul>

    <h3>Premis baru (pemasangan meter baru)</h3>
    <ul class="cards">
      <li class="card reveal"><h3>Syarikat</h3><ul><li>Perjanjian Jual Beli</li><li>CF (Borang F)</li><li>Borang 227B (Sistem Paip Dalaman) berlogo SAMB</li><li>Daftar SSM (Form 9) & senarai pengarah (Form 49)</li><li>Salinan IC seorang ahli lembaga pengarah & cop syarikat</li><li>Surat wakil & salinan IC wakil (jika diwakilkan)</li></ul></li>
      <li class="card reveal"><h3>Individu (geran rumah kampung)</h3><ul><li>Perjanjian Jual Beli</li><li>CF (Borang F)</li><li>Borang 227B (Sistem Paip Dalaman) berlogo SAMB</li><li>Alamat lengkap premis</li><li>Cukai pintu (S&P lebih 2 tahun)</li></ul></li>
      <li class="card reveal"><h3>Penyewa</h3><ul><li>Perjanjian Sewa Beli yang telah disetem</li><li>CF (Borang F)</li><li>Borang 227B (Sistem Paip Dalaman) berlogo SAMB</li><li>Alamat lengkap premis</li><li>Cukai pintu (S&P lebih 2 tahun)</li></ul></li>
    </ul>
    <div class="note reveal">%s<p>Bangunan yang telah ditamatkan penggunaan meter melebihi 6 bulan perlu didaftar semula melalui sistem e-Permohonan di Portal Rasmi SAMB sahaja.</p></div>

    <h2 id="cagaran" data-i18n="tocDep">Kadar cagaran</h2>
    <div class="table-wrap reveal">
      <table class="table">
        <caption>Jadual pembayaran cagaran permohonan bekalan air</caption>
        <thead><tr><th scope="col">Kod tarif</th><th scope="col">Jenis premis / perniagaan</th><th scope="col" class="num">Cagaran (RM)</th></tr></thead>
        <tbody>%s
        </tbody>
      </table>
    </div>

    <div class="page-cta reveal">
      <div><b data-i18n="ctaTariff">Semak kadar tarif air</b><span data-i18n="ctaTariffD">Ketahui caj minimum dan kadar per meter padu mengikut kategori.</span></div>
      <a class="btn btn--navy" href="kadar-tarif.html"><span data-i18n="sTariff">Kadar Tarif Air Negeri Melaka</span> <span aria-hidden="true">→</span></a>
    </div>
''' % (svg('factory'), svg('home'), svg('agent'), svg('doc'), svg('warn'), cl, svg('info'), rows),
 en(pLeadNew='How to apply for water supply for development projects, individual premises and change of ownership. (Detailed requirements are in Malay.)',
    toc='On this page', tocCh='e-Application', tocDev='Project developers', tocInd='Individual users', tocList='Checklist', tocDep='Deposit rates',
    chIntro='New water supply applications are made online through the SAMB e-Application system.',
    chDev='Project developers', chDevD='e-Application (Certifying Agency) for housing, industrial and development projects.',
    chUser='Users', chUserD='Individual applicants for residential or single-unit premises.', chPlumb='Plumbers', chPlumbD='Registered plumbers applying on behalf of users.',
    ctaTariff='Check water tariff rates', ctaTariffD='See the minimum charge and rate per cubic metre by category.'))

# ---------------------------------------------------------------- Pembayaran Bil
def ch(icon, key, title, items, navy=False):
    lis = ''.join('<li>%s</li>' % x for x in items)
    return '<li class="card%s reveal"><span class="card__ico">%s</span><h3 data-i18n="%s">%s</h3><ul>%s</ul></li>' % (' card--navy' if navy else '', svg(icon), key, title, lis)
build('pembayaran-bil.html', 'sPayBill', 'Pembayaran Bil', 'pLeadPay',
 'Pelbagai saluran untuk menjelaskan bil air anda — di kaunter, melalui ejen, dalam talian, kiosk atau pos.',
 'perkhidmatan', '''
    <div class="note note--warn reveal">%s<p>Semua bil hendaklah dijelaskan dalam masa <strong>14 hari</strong> dari tarikh bil dikeluarkan. Sekiranya gagal, pemotongan bekalan air akan dibuat.</p></div>

    <h2 data-i18n="payOnline">Dalam talian</h2>
    <ul class="cards">
      %s
      %s
    </ul>

    <h2 data-i18n="payCounter">Kaunter & ejen</h2>
    <ul class="cards">
      %s
      %s
    </ul>

    <h2 data-i18n="payKiosk">Kiosk layan diri</h2>
    <ol class="steps reveal">
      <li>Pilih bahasa</li><li>Pilih cara bayar</li><li>Masukkan nombor akaun</li><li>Masukkan nombor telefon</li><li>Masukkan jumlah</li>
    </ol>
    <p><strong>Lokasi kiosk:</strong> Ibu Pejabat SAMB, UTC, SAMB Bukit Sebukor, SAMB Alor Gajah, SAMB Masjid Tanah, SAMB Jasin dan SAMB Merlimau.</p>

    <h2 data-i18n="payPost">Pos & cek</h2>
    <ul class="cards">
      <li class="card reveal"><span class="card__ico">%s</span><h3>Secara pos</h3><p>Cek, draf bank atau kiriman wang pos dialamatkan kepada:<br><strong>Unit Kutipan, Syarikat Air Melaka Berhad</strong>, Wisma Air, Jalan Hang Tuah, 75300 Melaka.</p></li>
      <li class="card reveal"><span class="card__ico">%s</span><h3>Secara cek</h3><p>Cek hendaklah dipalang dan dibayar atas nama <strong>Syarikat Air Melaka Berhad</strong>. Tuliskan nama, nombor akaun dan nombor telefon di belakang cek. Sertakan komisen bagi cek luar: minimum RM0.50 atau 0.03%% daripada nilai cek, mengikut mana yang lebih tinggi.</p></li>
    </ul>

    <div class="note reveal">%s<p>Tunggakan bil yang dijelaskan di kaunter kutipan SAMB mengambil masa sekurang-kurangnya <strong>3 hari bekerja</strong> untuk dikemas kini dalam sistem pengebilan SAMB. Caj penyambungan akan dikenakan mengikut kadar yang telah ditetapkan.</p></div>

    <h2 data-i18n="payHours">Waktu operasi kaunter</h2>
    <div class="table-wrap reveal">
      <table class="table">
        <thead><tr><th scope="col">Zon</th><th scope="col">Hari</th><th scope="col">Waktu operasi</th></tr></thead>
        <tbody>
          <tr><th scope="row" rowspan="2">Ibu Pejabat</th><td>Isnin – Jumaat</td><td>8.15 pagi – 4.15 petang</td></tr>
          <tr><td>Sabtu & Ahad</td><td>Tutup</td></tr>
          <tr><th scope="row" rowspan="2">Kaunter daerah<br><small>Alor Gajah, Merlimau, Jasin, Masjid Tanah</small></th><td>Isnin – Jumaat</td><td>8.15 pagi – 4.15 petang</td></tr>
          <tr><td>Sabtu & Ahad</td><td>Tutup</td></tr>
          <tr><th scope="row">UTC</th><td colspan="2">Pembayaran bil air melalui kiosk layan diri yang disediakan</td></tr>
        </tbody>
      </table>
    </div>
''' % (svg('warn'),
       ch('online', 'payBank', 'Perbankan & e-bayar', ['BSN', 'CIMB Clicks', 'Maybank2u', 'RHB', 'Pos Malaysia Berhad', 'Melaka e-bayar'], True),
       ch('drop', 'payJom', 'JomPAY', ['Kod biller: <strong>1800</strong>', 'Melalui perbankan internet bank yang menyertai JomPAY']),
       ch('counter', 'payBranch', 'Kaunter SAMB', ['Ibu Pejabat SAMB', 'SAMB Alor Gajah', 'SAMB Masjid Tanah', 'SAMB Jasin', 'SAMB Merlimau']),
       ch('agent', 'payAgent', 'Agen kutipan', ['Bank Simpanan Nasional', 'Pejabat pos', 'Paylink Global']),
       svg('mail'), svg('cheque'), svg('info')),
 en(pLeadPay='Many ways to settle your water bill — at the counter, through agents, online, at a kiosk or by post. (Details are in Malay.)',
    payOnline='Online', payCounter='Counters & agents', payKiosk='Self-service kiosk', payPost='Post & cheque', payHours='Counter operating hours',
    payBank='Banking & e-bayar', payJom='JomPAY', payBranch='SAMB counters', payAgent='Collection agents'),
 hero='assets/img/site/wisma-air.jpg')

# ---------------------------------------------------------------- Kadar Tarif
build('kadar-tarif.html', 'sTariff', 'Kadar Tarif Air Negeri Melaka', 'pLeadTariff',
 'Kadar tarif baharu bekalan air di bawah Mekanisme Penetapan Tarif (TSM), berkuat kuasa 1 Ogos 2025.',
 'perkhidmatan', '''
    <div class="table-wrap reveal">
      <table class="table">
        <caption>Kadar tarif baharu mengikut struktur dan jenis penggunaan</caption>
        <thead><tr><th scope="col">Kod</th><th scope="col">Kategori</th><th scope="col" class="num">Caj minimum (RM)</th><th scope="col" class="num">RM / m³</th></tr></thead>
        <tbody>
          <tr class="group"><th scope="row">01</th><th scope="row" colspan="1">Domestik (kediaman)</th><td class="num">9.40</td><td></td></tr>
          <tr class="sub-row"><td></td><th scope="row">0 – 20 m³</th><td></td><td class="num">0.94</td></tr>
          <tr class="sub-row"><td></td><th scope="row">21 – 35 m³</th><td></td><td class="num">1.69</td></tr>
          <tr class="sub-row"><td></td><th scope="row">Melebihi 35 m³</th><td></td><td class="num">2.26</td></tr>
          <tr class="group"><th scope="row">03</th><th scope="row">Domestik (meter pukal perumahan)</th><td class="num">25.00</td><td class="num">2.22</td></tr>
          <tr class="group"><th scope="row">02</th><th scope="row">Perniagaan / industri / kerajaan</th><td class="num">26.60</td><td></td></tr>
          <tr class="sub-row"><td></td><th scope="row">0 – 35 m³</th><td></td><td class="num">2.66</td></tr>
          <tr class="sub-row"><td></td><th scope="row">Melebihi 35 m³</th><td></td><td class="num">2.72</td></tr>
          <tr class="group"><th scope="row">06</th><th scope="row">Rumah ibadat / institusi kebajikan</th><td class="num">10.10</td><td class="num">1.01</td></tr>
          <tr class="group"><th scope="row">07</th><th scope="row">Perkapalan</th><td class="num">80.20</td><td class="num">8.02</td></tr>
          <tr class="group"><th scope="row">14</th><th scope="row">Pusat data</th><td class="num">53.20</td><td class="num">5.32</td></tr>
        </tbody>
      </table>
    </div>

    <div class="note reveal">%s<p>1 meter padu (m³) bersamaan 1,000 liter. Caj minimum dikenakan sekiranya jumlah bil bulanan kurang daripada caj minimum kategori berkenaan.</p></div>

    <figure class="figure reveal">
      <a href="assets/img/site/tarif-baharu.jpg" target="_blank" rel="noopener">
        <img src="assets/img/site/tarif-baharu.jpg" alt="Jadual kadar tarif baharu SAMB seperti yang diterbitkan" loading="lazy">
        <span class="figure__zoom">%s<span data-i18n="zoom">Lihat saiz penuh</span></span>
      </a>
      <figcaption data-i18n="tariffCap">Jadual kadar tarif baharu seperti yang diterbitkan oleh SAMB.</figcaption>
    </figure>

    <div class="page-cta reveal">
      <div><b data-i18n="ctaPay">Sedia untuk membayar?</b><span data-i18n="ctaPayD">Lihat semua saluran pembayaran bil air SAMB.</span></div>
      <a class="btn btn--navy" href="pembayaran-bil.html"><span data-i18n="sPayBill">Pembayaran Bil</span> <span aria-hidden="true">→</span></a>
    </div>
''' % (svg('info'), svg('zoom')),
 en(pLeadTariff='New water tariff rates under the Tariff Setting Mechanism (TSM), effective 1 August 2025. (Table labels are in Malay.)', zoom='View full size',
    tariffCap='The new tariff table as published by SAMB.', ctaPay='Ready to pay?', ctaPayD='See all SAMB water bill payment channels.'),
 hero='assets/img/site/nrw.jpg')

# ---------------------------------------------------------------- Hubungi Kami
def br(name, addr):
    return '<li class="card reveal"><span class="card__ico">%s</span><h3>%s</h3><p>%s</p></li>' % (svg('pin'), name, addr)
build('hubungi-kami.html', 'contactTitle', 'Hubungi Kami', 'pLeadContact',
 'Kami sedia membantu. Hubungi ibu pejabat atau kunjungi cawangan SAMB yang berhampiran.',
 'hubungi', '''
    <ul class="cards">
      <li class="card card--navy reveal"><span class="card__ico">%s</span><h3 data-i18n="hotline">Talian Aduan 24 Jam</h3><p><a href="tel:15800" style="font-size:30px;font-weight:800;color:#fff">15800</a></p></li>
      <li class="card reveal"><span class="card__ico">%s</span><h3>WhatsApp</h3><p><a href="https://wa.me/60137515800"><strong>013-751 5800</strong></a><br><span data-i18n="waOnly">WhatsApp sahaja</span></p></li>
      <li class="card reveal"><span class="card__ico">%s</span><h3 data-i18n="cEmail">E-mel</h3><p><a href="mailto:aduan@samb.com.my"><strong>aduan@samb.com.my</strong></a></p></li>
    </ul>

    <h2 data-i18n="cHq">Ibu pejabat</h2>
    <div class="cards" style="grid-template-columns:1fr 1.4fr">
      <div class="card reveal"><span class="card__ico">%s</span><h3>Syarikat Air Melaka Berhad</h3><p>Lot 897, Wisma Air,<br>Jalan Hang Tuah,<br>75300 Melaka</p>
        <p style="margin-top:12px"><a class="btn btn--navy" href="https://maps.google.com/?q=Wisma+Air+Jalan+Hang+Tuah+Melaka" target="_blank" rel="noopener"><span data-i18n="map">Lihat Lokasi</span> <span aria-hidden="true">↗</span></a></p></div>
      <div class="map reveal"><iframe title="Peta lokasi Wisma Air, Melaka" loading="lazy" src="https://www.google.com/maps?q=Wisma+Air+Jalan+Hang+Tuah+Melaka&output=embed"></iframe></div>
    </div>

    <h2 data-i18n="cBranch">Cawangan</h2>
    <ul class="cards branches">
      %s
      %s
      %s
      %s
    </ul>

    <h2 data-i18n="payHours">Waktu operasi kaunter</h2>
    <div class="table-wrap reveal">
      <table class="table">
        <thead><tr><th scope="col">Zon</th><th scope="col">Hari</th><th scope="col">Waktu operasi</th></tr></thead>
        <tbody>
          <tr><th scope="row" rowspan="2">Ibu Pejabat</th><td>Isnin – Jumaat</td><td>8.15 pagi – 4.15 petang</td></tr>
          <tr><td>Sabtu & Ahad</td><td>Tutup</td></tr>
          <tr><th scope="row" rowspan="2">Kaunter daerah<br><small>Alor Gajah, Merlimau, Jasin, Masjid Tanah</small></th><td>Isnin – Jumaat</td><td>8.15 pagi – 4.15 petang</td></tr>
          <tr><td>Sabtu & Ahad</td><td>Tutup</td></tr>
          <tr><th scope="row">UTC</th><td colspan="2">Pembayaran bil air melalui kiosk layan diri yang disediakan</td></tr>
        </tbody>
      </table>
    </div>
''' % (svg('phone'), svg('wa'), svg('mail'), svg('build'),
       br('SAMB Merlimau', 'Jalan Batu Gajah,<br>77300 Merlimau, Melaka'),
       br('SAMB Jasin', 'Jalan Jasin Melaka,<br>77000 Jasin, Melaka'),
       br('SAMB Alor Gajah', 'Jalan Pengkalan,<br>78000 Alor Gajah, Melaka'),
       br('SAMB Masjid Tanah', '78300 Masjid Tanah,<br>Melaka')),
 en(pLeadContact='We are here to help. Contact our headquarters or visit your nearest SAMB branch.', cEmail='E-mail', cHq='Headquarters',
    cBranch='Branches', payHours='Counter operating hours'),
 hero='assets/img/site/wisma-air.jpg')

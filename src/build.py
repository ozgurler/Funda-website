# Builds index.html, tr/index.html and de/index.html from the content below and style.css.
# Run: python3 src/build.py
import sys,os,subprocess,json
LANGS=('en','tr','de')
L=sys.argv[1] if len(sys.argv)>1 else None
if L is None:  # no argument: build every language
    for l in LANGS: subprocess.run([sys.executable,os.path.abspath(__file__),l],check=True)
    sys.exit()
def T(en,tr,de): return {'en':en,'tr':tr,'de':de}[L]
F='<strong>Akpınar F</strong>'
FA=' <span class="fa">'+T("First author","İlk yazar","Erstautorin")+'</span>'
PUBS=[
(2026,F+', Mete Yeşil A, Hayran Turmuş G, Ömercioğlu E, Metin Baz H, … Çelik P',"Association of age and geographic region with developmental profiles in developmental-behavioural paediatrics: a multicentre cross-sectional study from Türkiye","BMJ Paediatrics Open","10(1):e005365","10.1136/bmjpo-2026-005365"),
(2026,F+', Yılmaz B, Hayran Turmuş G, … Çelik P',"Parental vaccine refusal in children with developmental risks or difficulties","Acta Paediatrica","","10.1111/apa.70798"),
(2026,F+', Koca Yozgat A, Hayran Turmuş G, Özdereli Z, Öztürk Emiral G, Çelik P, Yaşar Özbek N',"Life participation and adaptive functioning of immigrant and non-immigrant children with β-thalassemia in Türkiye: an ICF-based study","Journal of Immigrant and Minority Health","","10.1007/s10903-026-01975-z"),
(2025,'Ömercioğlu E, Özçelik E, '+F+', Özdereli Z, Öztürk E, Acar BÇ, Çelik P',"Autoinflammatory periodic fever syndromes in preschoolers: neurodevelopmental, behavioral, and maternal psychosocial outcomes","European Journal of Pediatrics","184(12):783","10.1007/s00431-025-06566-y"),
(2025,'Ömercioğlu E, '+F+', Hayran Turmuş G, … Çelik P',"Investigation of the relationship between language skills and behavioral problems in children assessed for language and speech delay","Turkish Journal of Pediatric Disease","19(6):345–350","10.12956/TJPD.2025.1123"),
(2025,'Çelik P, Yılmaz D, Yüksel F, '+F+', Karabağ K, Uzun AK, Dibek Mısırlıoğlu E',"Behavioral feeding problems and parenting stress in toddlers with food protein–induced allergic proctocolitis","Annals of Allergy, Asthma &amp; Immunology","134(2):223–230","10.1016/j.anai.2024.11.003"),
(2024,F+', Çelik P',"Language delay in children","Turkish Journal of Pediatric Disease","18(4):260–265","10.12956/tchd.1475173"),
(2022,'Özalp Akın E, Eminoğlu FT, Doğulu N, Koç Yekedüz M, Öncül U, '+F+', Hayran G',"Unmet needs of children with inherited metabolic disorders in the COVID-19 pandemic","Turkish Archives of Pediatrics","57(3):335–341","10.5152/turkarchpediatr.2022.21367"),
(2021,'Bingöler Pekcici EB, Gümüş Doğan D, Özalp Akın E, Büyükavcı A, '+F+', Hayran G, Arslan N, Doğanay B, Öztürk Ertem İ',"Referral trends in two pioneering developmental-behavioral pediatric centers in Turkey","Journal of Developmental &amp; Behavioral Pediatrics","42(3):227–233","10.1097/dbp.0000000000000881"),
(2021,'Gürses D, '+F+', Doğan M',"Mean platelet volume and the ratio of mean platelet volume/platelet count in acute rheumatic fever","The Journal of Pediatric Research","8(2):176–180","10.4274/jpr.galenos.2020.57614"),
(2021,'Bingöler Pekcici EB, Özalp Akın E, '+F+', Hayran G, Keleş C, Yağbasan B, Kurşun N, Öztürk Ertem İ',"Family-centeredness of services for young children with Down syndrome: an observational study from Turkey","Turkish Journal of Medical Sciences","51(1):246–255","10.3906/sag-2009-76"),
(2020,F+', Polat A, Balcı YI, Akça H, Şenol H, Tokgün O',"MicroRNA expression profiles and changes with treatment on childhood leukemias","International Journal of Hematology and Oncology (UHOD)","30(2):72–80","10.4999/uhod.204076"),
(2018,'Polat A, <strong>Özgürler Akpınar F</strong>, Işık Balcı Y, … Evrengül H',"A case of acute lymphoblastic leukemia with isolated orbital relapse","Meandros Medical and Dental Journal","19(2):168–170","10.4274/meandros.2066"),
(2016,'Işık Balcı Y, Nuray E, Polat A, Enli Y, <strong>Özgürler F</strong>, Akın M',"Pentraxin-3 levels in beta thalassemia major and minor patients and its relationship with antioxidant capacity and total oxidant stress","Journal of Pediatric Hematology/Oncology","38(1):12–16","10.1097/MPH.0000000000000466"),
(2014,'Fırıncı F, <strong>Özgürler F</strong>, Doğan M, … Mete E',"A 4-month-old infant with cough and fever","Pediatric Annals","43(4):139–140","10.3928/00904481-20140325-05"),
(2014,'Polat A, <strong>Özgürler F</strong>, Işık Balcı Y, Koçyiğit A, Tan M',"Hereditary spherocytosis and wandering spleen","Pediatric Hematology and Oncology","31(1):101–103","10.3109/08880018.2013.831150"),
]
assert len(PUBS)==16
def pub(p):
    y,a,t,j,d,doi=p
    fa=a.startswith(F)
    return f'<li{" class=first" if fa else ""}><a href="https://doi.org/{doi}" hreflang="en">{t}</a>{FA if fa else ""}<p>{a}</p><p><i>{j}</i>, {y}{"; "+d if d else ""}</p></li>'
def years():
    o='';last=None
    for p in PUBS:
        if p[0]!=last:
            if last: o+='</ol></div>'
            o+=f'<div class="yr"><h3>{p[0]}</h3><ol class="pl">';last=p[0]
        o+=pub(p)
    return o+'</ol></div>'
def rows(items): return '<dl class="rows">'+''.join(f'<div><dt>{a}</dt><dd>{b}{"<p>"+c+"</p>" if c else ""}</dd></div>' for a,b,c in items)+'</dl>'
def pct(v):
    c=str(v).replace('.',',');return T(f'{v}%','%'+c,c+'\u00a0%')
def bars(ttl,a,b):
    return f'<div class="pair"><h4>{ttl}</h4>'+''.join(f'<div class="bar {c}"><span>{l}</span><i style="width:{v}%"></i><b style="margin-left:calc({v}% + 10px)">{pct(v)}</b></div>' for c,l,v in[('y',T("24 months and under","24 ay ve altı","24 Monate und jünger"),a),('o',T("Over 24 months","24 aydan büyük","Älter als 24 Monate"),b)])+'</div>'
ABH=T("Ankara Bilkent City Hospital","Ankara Bilkent Şehir Hastanesi","Ankara Bilkent City Hospital")
HU=T("Hacettepe University","Hacettepe Üniversitesi","Hacettepe-Universität")
AU=T("Ankara University","Ankara Üniversitesi","Universität Ankara")
PU=T("Pamukkale University","Pamukkale Üniversitesi","Pamukkale-Universität")
THESIS=T("Evaluation of copy number variations and microRNA expression in children with cognitive delay and their siblings, considering environmental factors","Bilişsel gecikmesi olan çocuklarda ve kardeşlerinde kopya sayısı değişikliklerinin ve mikroRNA ifadesinin çevresel etkenlerle birlikte değerlendirilmesi","Untersuchung von Kopienzahlvarianten und microRNA-Expression bei Kindern mit kognitiver Entwicklungsverzögerung und ihren Geschwistern unter Berücksichtigung von Umweltfaktoren")
EDU=[
(T("2022 to present","2022’den beri","Seit 2022"),T("PhD in Genetics","Genetik doktorası","Promotion (PhD) in Genetik"),HU+T(" Faculty of Medicine, Department of Genetics. Supervisor: Prof. G. Eda Utine"," Tıp Fakültesi, Genetik Anabilim Dalı. Danışman: Prof. Dr. G. Eda Utine",", Medizinische Fakultät, Institut für Genetik. Betreuerin: Prof. G. Eda Utine")),
("2018–2021",T("Subspecialty in Developmental Pediatrics","Gelişimsel Pediatri yan dal uzmanlığı","Subspezialisierung in Entwicklungspädiatrie"),AU+T(" Faculty of Medicine, Division of Developmental Pediatrics"," Tıp Fakültesi, Gelişimsel Pediatri Bilim Dalı",", Medizinische Fakultät, Abteilung für Entwicklungspädiatrie")),
("2011–2015",T("Residency in Pediatrics","Çocuk Sağlığı ve Hastalıkları uzmanlığı","Facharztausbildung in Kinder- und Jugendmedizin"),PU+T(" Faculty of Medicine, Department of Pediatrics"," Tıp Fakültesi, Çocuk Sağlığı ve Hastalıkları Anabilim Dalı",", Medizinische Fakultät, Klinik für Kinder- und Jugendmedizin")),
("2004–2010",T("MD (English program)","Tıp doktoru (İngilizce program)","Medizinstudium (englischsprachiges Programm)"),HU+T(" Faculty of Medicine"," Tıp Fakültesi",", Medizinische Fakultät")),
]
EXP=[
(T("Aug 2021 to present","Ağu 2021’den beri","Seit Aug. 2021"),T("Specialist in Developmental Pediatrics","Gelişimsel Pediatri Uzmanı","Fachärztin für Entwicklungspädiatrie"),ABH),
(T("Jan 2018 – Apr 2021","Oca 2018 – Nis 2021","Jan. 2018 – Apr. 2021"),T("Subspecialty training in Developmental Pediatrics","Gelişimsel Pediatri yan dal eğitimi","Weiterbildung in Entwicklungspädiatrie"),AU),
(T("Apr 2016 – Jan 2018","Nis 2016 – Oca 2018","Apr. 2016 – Jan. 2018"),T("Pediatrician","Çocuk Sağlığı ve Hastalıkları Uzmanı","Kinderärztin"),T("Afyonkarahisar Dinar State Hospital","Afyonkarahisar Dinar Devlet Hastanesi","Staatliches Krankenhaus Dinar, Afyonkarahisar")),
(T("Jan – Apr 2016","Oca – Nis 2016","Jan. – Apr. 2016"),T("Pediatrician","Çocuk Sağlığı ve Hastalıkları Uzmanı","Kinderärztin"),T("Ağrı State Hospital","Ağrı Devlet Hastanesi","Staatliches Krankenhaus Ağrı")),
(T("Apr 2011 – Nov 2015","Nis 2011 – Kas 2015","Apr. 2011 – Nov. 2015"),T("Pediatrics resident","Çocuk Sağlığı ve Hastalıkları araştırma görevlisi","Assistenzärztin, Kinder- und Jugendmedizin"),PU),
(T("Nov 2010 – Apr 2011","Kas 2010 – Nis 2011","Nov. 2010 – Apr. 2011"),T("General practitioner","Pratisyen hekim","Allgemeinärztin"),T("Çavdır Community Health Center, Burdur","Çavdır Toplum Sağlığı Merkezi, Burdur","Gemeindegesundheitszentrum Çavdır, Burdur")),
]
QUAL=[
("2021",T("Subspecialist qualification in Developmental Pediatrics, Türkiye","Gelişimsel Pediatri yan dal uzmanlık belgesi, Türkiye","Subspezialisierung Entwicklungspädiatrie, Türkei"),""),
("2015",T("Specialist qualification in Pediatrics, Türkiye","Çocuk Sağlığı ve Hastalıkları uzmanlık belgesi, Türkiye","Fachärztin für Kinder- und Jugendmedizin, Türkei"),""),
(T("Licence","Ruhsat","Approbation"),T("Licensed to practise medicine in Türkiye","Türkiye’de hekimlik ruhsatı","Ärztliche Zulassung in der Türkei"),""),
]
CERT=[
(T("Trainer","Eğitici","Trainerin"),T("Guide for Monitoring Child Development (GMCD) training course","Gelişimi İzleme ve Destekleme Rehberi (GİDR) eğitim kursu","Schulungskurs zum Guide for Monitoring Child Development (GMCD)"),""),
("ADOS-2",T("Autism Diagnostic Observation Schedule, Second Edition","Otizm Tanı Gözlem Çizelgesi, 2. sürüm","Diagnostische Beobachtungsskala für Autistische Störungen, 2. Ausgabe"),""),
("HINE",T("Hammersmith Infant Neurological Examination","Hammersmith Bebek Nörolojik Muayenesi","Hammersmith Infant Neurological Examination"),""),
("Bayley-4",T("Bayley Scales of Infant and Toddler Development, Fourth Edition","Bayley Bebek ve Küçük Çocuk Gelişim Ölçekleri, 4. sürüm","Bayley Scales of Infant and Toddler Development, 4. Ausgabe"),""),
]
AWARD=[("2025",T("Martin Bax Poster Prize","Martin Bax Poster Ödülü","Martin-Bax-Posterpreis"),T("27th International SSBP Research Symposium, Amsterdam. Poster: Adaptive functioning, behavioural problems and strength-based profiles in children with Williams syndrome","27. Uluslararası SSBP Araştırma Sempozyumu, Amsterdam. Poster: Williams sendromlu çocuklarda uyumsal işlevsellik, davranış sorunları ve güçlü yön profilleri","27. Internationales SSBP-Forschungssymposium, Amsterdam. Poster: Adaptive Funktionen, Verhaltensprobleme und stärkenorientierte Profile bei Kindern mit Williams-Syndrom"))]
MEM=[("IDPA","International Developmental Pediatrics Association",""),("SSBP","Society for the Study of Behavioural Phenotypes",""),("EACD","European Academy of Childhood Disability","")]
LANG=[(T("Turkish","Türkçe","Türkisch"),T("Native","Ana dil","Muttersprache"),""),(T("English","İngilizce","Englisch"),"C1",""),(T("German","Almanca","Deutsch"),"B2","")]
THES=[
(T("PhD, ongoing","Doktora, sürüyor","Promotion, laufend"),THESIS,T("Supervisor: Prof. G. Eda Utine, Department of Pediatric Genetics, ","Danışman: Prof. Dr. G. Eda Utine, Çocuk Genetik Bilim Dalı, ","Betreuerin: Prof. G. Eda Utine, Abteilung für Pädiatrische Genetik, ")+HU),
(T("Residency","Uzmanlık","Facharztarbeit"),T("Prognostic effect of microRNAs on childhood hematologic malignancies","Çocukluk çağı hematolojik malignitelerinde mikroRNA’ların prognostik etkisi","Prognostische Bedeutung von microRNAs bei hämatologischen Malignomen im Kindesalter"),T("Supervisor: Prof. Aziz Polat, Department of Pediatric Hematology and Oncology, ","Danışman: Prof. Dr. Aziz Polat, Çocuk Hematoloji ve Onkoloji Bilim Dalı, ","Betreuer: Prof. Aziz Polat, Abteilung für Pädiatrische Hämatologie und Onkologie, ")+PU),
]
ROLE=T("Developmental-Behavioral Pediatrician","Gelişimsel Pediatri Uzmanı","Kinderärztin für Entwicklungspädiatrie")
NAV=[("home",T("About","Hakkında","Über mich")),("research",T("Research","Araştırma","Forschung")),("publications",T("Publications","Yayınlar","Publikationen")),("cv","CV"),("contact",T("Contact","İletişim","Kontakt"))]
SEL=[PUBS[0],PUBS[2],PUBS[1],PUBS[8]]
import json
def ref(l,d): return f'<a href="https://doi.org/{d}">{l}</a>'
def theme(h,p,refs): return f'<div><h4>{h}</h4><div><p>{p}</p><p class="s">{", ".join(refs)}</p></div></div>'
THEMES='<h3>'+T("Research themes","Araştırma temaları","Forschungsthemen")+'</h3><div class="themes">'+theme(
 T("Early development and developmental assessment","Erken gelişim ve gelişimsel değerlendirme","Frühe Entwicklung und Entwicklungsdiagnostik"),
 T("Which children are referred, at what age and with what needs, and how language delay presents.","Hangi çocukların, hangi yaşta ve hangi gereksinimlerle yönlendirildiği ve dil gecikmesinin nasıl ortaya çıktığı.","Welche Kinder in welchem Alter und mit welchem Bedarf vorgestellt werden und wie sich eine Sprachverzögerung zeigt."),
 [ref("BMJ Paediatr Open 2026","10.1136/bmjpo-2026-005365"),ref("Acta Paediatr 2026","10.1111/apa.70798"),ref("Turk J Pediatr Dis 2025","10.12956/TJPD.2025.1123"),ref("Turk J Pediatr Dis 2024","10.12956/tchd.1475173"),ref("J Dev Behav Pediatr 2021","10.1097/dbp.0000000000000881")])+theme(
 T("Genetic conditions and neurodevelopment","Genetik durumlar ve nörogelişim","Genetische Erkrankungen und neuronale Entwicklung"),
 T("Cognitive and adaptive development in children with 22q11.2 deletion, Williams and Down syndromes.","22q11.2 delesyon, Williams ve Down sendromlu çocuklarda bilişsel ve uyumsal gelişim.","Kognitive und adaptive Entwicklung bei Kindern mit 22q11.2-Deletions-, Williams- und Down-Syndrom."),
 [T("Cogn Behav Neurol, in press","Cogn Behav Neurol, baskıda","Cogn Behav Neurol, im Druck"),T("SSBP poster 2025","SSBP posteri 2025","SSBP-Poster 2025"),ref("Turk J Med Sci 2021","10.3906/sag-2009-76")])+theme(
 T("Development in chronic illness","Süregen hastalıkta gelişim","Entwicklung bei chronischer Krankheit"),
 T("Development, behavior and family strain in children with thalassemia, periodic fever syndromes, food allergy and metabolic disorders.","Talasemi, periyodik ateş sendromları, besin alerjisi ve metabolik hastalığı olan çocuklarda gelişim, davranış ve ailenin yükü.","Entwicklung, Verhalten und familiäre Belastung bei Kindern mit Thalassämie, periodischen Fiebersyndromen, Nahrungsmittelallergie und Stoffwechselerkrankungen."),
 [ref("J Immigr Minor Health 2026","10.1007/s10903-026-01975-z"),ref("Eur J Pediatr 2025","10.1007/s00431-025-06566-y"),ref("Ann Allergy Asthma Immunol 2025","10.1016/j.anai.2024.11.003"),ref("Turk Arch Pediatr 2022","10.5152/turkarchpediatr.2022.21367")])+'</div><p class="m s">'+T("A further interest is evolutionary medicine and neurodevelopment.","Bir diğer ilgi alanı evrimsel tıp ve nörogelişimdir.","Ein weiteres Interesse gilt der evolutionären Medizin und der neuronalen Entwicklung.")+'</p>'
FIGS=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in[
 (T("3,342","3.342","3.342"),T("children assessed","değerlendirilen çocuk","untersuchte Kinder")),
 ("12",T("centres across Türkiye","Türkiye genelinde merkez","Zentren in der Türkei")),
 (T("19 mo","19 ay","19 Mon."),T("median age","ortanca yaş","medianes Alter")),
 (pct(39.7),T("with expressive language delay","ifade edici dil gecikmesi","mit expressiver Sprachverzögerung"))])
CAP=T("Each bar is the share of children within that age group, so a pair does not add up to 100%.","Her çubuk, o yaş grubundaki çocukların oranını gösterir; bu nedenle iki çubuğun toplamı %100 etmez.","Jeder Balken zeigt den Anteil der Kinder innerhalb der jeweiligen Altersgruppe; ein Balkenpaar ergibt daher nicht 100\u00a0%.")
ONGO=[(T("PhD, since 2022","Doktora, 2022’den beri","Promotion, seit 2022"),THESIS,T("Department of Genetics, Hacettepe University. Supervisor: Prof. G. Eda Utine","Genetik Anabilim Dalı, Hacettepe Üniversitesi. Danışman: Prof. Dr. G. Eda Utine","Institut für Genetik, Hacettepe-Universität. Betreuerin: Prof. G. Eda Utine")),
 (T("In press","Baskıda","Im Druck"),T("Early cognitive trajectories in children with 22q11.2 deletion syndrome: a retrospective longitudinal study","22q11.2 delesyon sendromlu çocuklarda erken bilişsel gelişim seyri: geriye dönük uzunlamasına bir çalışma","Frühe kognitive Entwicklungsverläufe bei Kindern mit 22q11.2-Deletionssyndrom: eine retrospektive Längsschnittstudie"),T("First author. Accepted by <i>Cognitive and Behavioral Neurology</i>, November 2026","İlk yazar. <i>Cognitive and Behavioral Neurology</i> dergisinde kabul edildi, Kasım 2026","Erstautorin. Angenommen von <i>Cognitive and Behavioral Neurology</i>, November 2026"))]
DESC=T("Funda Akpınar, MD. Developmental-behavioral pediatrician at Ankara Bilkent City Hospital and PhD candidate in genetics at Hacettepe University. Research, publications and CV.",
"Uzm. Dr. Funda Akpınar. Ankara Bilkent Şehir Hastanesi’nde gelişimsel pediatri uzmanı ve Hacettepe Üniversitesi’nde genetik doktora adayı. Araştırmalar, yayınlar ve özgeçmiş.",
"Dr. Funda Akpınar. Kinderärztin für Entwicklungspädiatrie am Ankara Bilkent City Hospital und Doktorandin im Fach Genetik an der Hacettepe-Universität. Forschung, Publikationen und Lebenslauf.")
TITLE=T("Funda Akpınar, MD | Developmental-Behavioral Pediatrician","Dr. Funda Akpınar | Gelişimsel Pediatri Uzmanı","Dr. Funda Akpınar | Kinderärztin für Entwicklungspädiatrie")
BASE='https://www.fundaakpinar.com'
PATH={'en':'/','tr':'/tr/','de':'/de/'}
OGL={'en':'en_US','tr':'tr_TR','de':'de_DE'}
PERSON={"@context":"https://schema.org","@type":"Person","name":"Funda Akpınar","alternateName":["Funda Özgürler","Funda Özgürler Akpınar"],"honorificSuffix":"MD","jobTitle":"Developmental-Behavioral Pediatrician","worksFor":{"@type":"Hospital","name":"Ankara Bilkent City Hospital"},"affiliation":{"@type":"CollegeOrUniversity","name":"Hacettepe University"},"alumniOf":["Hacettepe University","Pamukkale University","Ankara University"],"knowsLanguage":["tr","en","de"],"award":"Martin Bax Poster Prize 2025, Society for the Study of Behavioural Phenotypes","knowsAbout":["Developmental-behavioral pediatrics","Early childhood development","Genetic conditions and neurodevelopment"],"address":{"@type":"PostalAddress","addressLocality":"Ankara","addressCountry":"TR"},"url":"https://www.fundaakpinar.com/","image":"https://www.fundaakpinar.com/portrait.jpg","sameAs":["https://orcid.org/0000-0002-4624-1382","https://tr.linkedin.com/in/funda-akpinar"]}
# Structured data: her profile plus one ScholarlyArticle per paper. FULL holds the complete
# author lists (from Crossref) for papers whose authors are shortened with … on the page.
import html as _h
PID=BASE+'/#person'
PERSON.pop('@context',None)
PERSON['@id']=PID
FULL={"10.1136/bmjpo-2026-005365": ["Funda Akpinar", "Ayse Mete Yesil", "Gamze Hayran Turmus", "Emel Omercioglu", "Halise Metin Baz", "Selin Ince Acici", "Kezban Karabag", "Aysen Akbas", "Senay Guven Baysal", "Feyzullah Necati Arslan", "Nuran Celenk", "Derya Ay", "Evin Ilter Bahadur", "Zehra Vatansever", "Tugce Guzelkas", "Şeyma Kılınç", "Azize Buyukkoc", "Pelin Celik"], "10.1111/apa.70798": ["Funda Akpinar", "Begum Yilmaz", "Gamze Hayran Turmus", "Dilan Yesiloglu", "Gulsum Ozturk Emiral", "Aysun Kara", "Pelin Celik"], "10.12956/TJPD.2025.1123": ["Emel Ömercioğlu", "Funda Akpınar", "Gamze Hayran Turmuş", "Ayşe Mete Yeşil", "Gözde Şahin", "Pelin Çelik"], "10.4274/meandros.2066": ["Aziz Polat", "Funda Özgürler Akpınar", "Yasemin Işık Balcı", "Semra Acer", "Ali Koçyiğit", "Havva Evrengül"], "10.3928/00904481-20140325-05": ["Fatih Firinci", "Funda Özgürler", "Mustafa Dogan", "Ilker Devrim", "Tekin Nacaroglu", "Ali Kocyigit", "Emin Mete"]}
def authors(p):
    if '…' in p[1]: return [{'@id':PID} if n.split()[0]=='Funda' else {'@type':'Person','name':n} for n in FULL[p[5]]]
    return [{'@id':PID} if '<strong>' in n else {'@type':'Person','name':n} for n in p[1].split(', ')]
ARTICLES=[{'@type':'ScholarlyArticle','@id':'https://doi.org/'+p[5],'headline':p[2],'author':authors(p),'datePublished':str(p[0]),'isPartOf':{'@type':'Periodical','name':_h.unescape(p[3])},'url':'https://doi.org/'+p[5],'identifier':{'@type':'PropertyValue','propertyID':'DOI','value':p[5]}} for p in PUBS]
GRAPH={'@context':'https://schema.org','@graph':[{'@type':'ProfilePage','@id':BASE+PATH[L],'url':BASE+PATH[L],'inLanguage':L,'dateModified':'2026-12-31','mainEntity':{'@id':PID}},PERSON]+ARTICLES}
META=''.join([
 '<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">\n',
 f'<link rel="canonical" href="{BASE}{PATH[L]}">',
 ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{PATH[l]}">' for l in LANGS),
 f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n',
 f'<meta property="og:type" content="profile"><meta property="og:title" content="Funda Akpınar, MD"><meta property="og:description" content="{DESC}"><meta property="og:url" content="{BASE}{PATH[L]}"><meta property="og:site_name" content="Funda Akpınar, MD"><meta property="og:locale" content="{OGL[L]}"><meta property="og:image" content="{BASE}/portrait.jpg"><meta property="og:image:width" content="800"><meta property="og:image:height" content="1000">\n',
 f'<meta name="twitter:card" content="summary"><meta name="twitter:title" content="Funda Akpınar, MD"><meta name="twitter:description" content="{DESC}"><meta name="twitter:image" content="{BASE}/portrait.jpg">\n',
 '<script type="application/ld+json">'+json.dumps(GRAPH,ensure_ascii=False)+'</script>'])
LANGSW=''.join(f'<a href="{PATH[l]}" hreflang="{l}" lang="{l}" aria-label="{n}"'+(' aria-current="true"' if l==L else '')+f'>{l.upper()}</a>' for l,n in (('en','English'),('tr','Türkçe'),('de','Deutsch')))
ALT=T("Portrait of Funda Akpınar","Funda Akpınar’ın portresi","Porträt von Funda Akpınar")
import os
HERE=os.path.dirname(os.path.abspath(__file__))
CSS=open(os.path.join(HERE,'style.css'),encoding='utf-8').read()
html=f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><title>{TITLE}</title>
<meta name="description" content="{DESC}"><meta name="viewport" content="width=device-width,initial-scale=1">
{META}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=Public+Sans:wght@400;500;600&display=swap">
<style>{CSS}</style></head><body>
<header><div class="w bar"><a class="brand" href="#home">Funda Akpınar, MD</a>
<nav aria-label="Sections">{''.join(f'<a href="#{i}">{l}</a>' for i,l in NAV)}</nav>
<div class="lang">{LANGSW}</div></div></header>
<main>
<section id="home" class="on"><div class="w">
<div class="top"><div><h1>Funda Akpınar, <span class="nb">MD</span></h1>
<p class="role">{ROLE}</p>
<p class="aff">{ABH}<br>{T("PhD candidate in Genetics, Hacettepe University","Genetik doktora adayı, Hacettepe Üniversitesi","Doktorandin im Fach Genetik, Hacettepe-Universität")}<br>{T("Ankara, Türkiye","Ankara, Türkiye","Ankara, Türkei")}</p>
<p class="links"><a href="https://orcid.org/0000-0002-4624-1382">ORCID</a><a href="https://tr.linkedin.com/in/funda-akpinar">LinkedIn</a><a href="#cv">CV</a><a href="#contact">{T("Contact","İletişim","Kontakt")}</a></p></div>
<img class="photo" src="/portrait.jpg" width="800" height="1000" alt="{ALT}"></div>
<div class="two"><div class="bio">
<p>{T("Funda Akpınar is a developmental-behavioral pediatrician at Ankara Bilkent City Hospital, where she assesses infants and young children with developmental difficulties. She is also a PhD candidate in genetics at Hacettepe University.",
"Funda Akpınar, Ankara Bilkent Şehir Hastanesi’nde gelişimsel pediatri uzmanıdır; gelişimsel güçlükleri olan bebekleri ve küçük çocukları değerlendirir. Aynı zamanda Hacettepe Üniversitesi’nde genetik doktora adayıdır.",
"Funda Akpınar ist Kinderärztin für Entwicklungspädiatrie am Ankara Bilkent City Hospital, wo sie Säuglinge und Kleinkinder mit Entwicklungsauffälligkeiten untersucht. Zugleich promoviert sie in Genetik an der Hacettepe-Universität.")}</p>
<p>{T("She studied medicine at Hacettepe University, trained in pediatrics at Pamukkale University and completed her subspecialty in developmental pediatrics at Ankara University in 2021.",
"Tıp eğitimini Hacettepe Üniversitesi’nde, çocuk sağlığı ve hastalıkları uzmanlığını Pamukkale Üniversitesi’nde tamamladı; gelişimsel pediatri yan dal uzmanlığını 2021’de Ankara Üniversitesi’nde aldı.",
"Sie studierte Medizin an der Hacettepe-Universität, absolvierte ihre pädiatrische Facharztausbildung an der Pamukkale-Universität und schloss 2021 ihre Subspezialisierung in Entwicklungspädiatrie an der Universität Ankara ab.")}</p>
<p>{T("Her research covers early childhood development and genetic conditions in children with developmental difficulties, including 22q11.2 deletion syndrome, Williams syndrome and Down syndrome. In 2025 she received the Martin Bax Poster Prize at the SSBP research symposium in Amsterdam.",
"Araştırmaları erken çocukluk gelişimini ve gelişimsel güçlükleri olan çocuklardaki genetik durumları kapsar; bunlar arasında 22q11.2 delesyon sendromu, Williams sendromu ve Down sendromu yer alır. 2025’te Amsterdam’daki SSBP araştırma sempozyumunda Martin Bax Poster Ödülü’nü aldı.",
"Ihre Forschung gilt der frühkindlichen Entwicklung und genetischen Erkrankungen bei Kindern mit Entwicklungsauffälligkeiten, darunter das 22q11.2-Deletionssyndrom, das Williams-Syndrom und das Down-Syndrom. 2025 erhielt sie den Martin-Bax-Posterpreis beim SSBP-Forschungssymposium in Amsterdam.")}</p></div>
<dl class="glance">
<div><dt>16</dt><dd>{T("published peer-reviewed papers, five as first author","yayımlanmış hakemli makale, beşinde ilk yazar","veröffentlichte begutachtete Arbeiten, fünf als Erstautorin")}</dd></div>
<div><dt>2025</dt><dd>{T("Martin Bax Poster Prize, SSBP","Martin Bax Poster Ödülü, SSBP","Martin-Bax-Posterpreis, SSBP")}</dd></div>
<div><dt>3</dt><dd>{T("languages: Turkish, English (C1), German (B2)","dil: Türkçe, İngilizce (C1), Almanca (B2)","Sprachen: Türkisch, Englisch (C1), Deutsch (B2)")}</dd></div></dl></div>
<h2>{T("Selected publications","Seçilmiş yayınlar","Ausgewählte Publikationen")}</h2>
<ol class="pl sel">{''.join(pub(p) for p in SEL)}</ol>
<p class="more"><a href="#publications">{T("Complete publication list","Tüm yayın listesi","Vollständige Publikationsliste")}</a></p>
</div></section>

<section id="research"><div class="w">
<h2 class="pt">{T("Research","Araştırma","Forschung")}</h2>
<p class="lead">{T("Her work asks which children reach developmental pediatrics, when, and with what needs, and how genetic conditions shape early development.","Çalışmaları, gelişimsel pediatriye hangi çocukların, ne zaman ve hangi gereksinimlerle ulaştığını ve genetik durumların erken gelişimi nasıl biçimlendirdiğini araştırır.","Ihre Arbeit fragt, welche Kinder wann und mit welchem Bedarf in die Entwicklungspädiatrie kommen und wie genetische Erkrankungen die frühe Entwicklung prägen.")}</p>
{THEMES}
<h3>{T("Featured study","Öne çıkan çalışma","Ausgewählte Studie")}</h3>
<dl class="figs">{FIGS}</dl>
<div class="study"><div>
<p class="find">{T("Younger children arrive with medical risk, older ones with delayed speech","Küçük çocuk tıbbi riskle, büyük çocuk konuşma gecikmesiyle geliyor","Jüngere Kinder kommen mit medizinischen Risiken, ältere mit verzögerter Sprache")}</p>
<p>{T("As first author, she led the analysis of children aged 0–8 at their first assessment in developmental-behavioural paediatrics centres, between January and March 2025. Expressive language delay was the most common finding.",
"İlk yazar olarak, Ocak–Mart 2025 arasında gelişimsel pediatri merkezlerine ilk kez başvuran 0–8 yaş arası çocukların verilerini inceledi. En sık bulgu ifade edici dil gecikmesiydi.",
"Als Erstautorin wertete sie die Daten von Kindern im Alter von 0 bis 8 Jahren aus, die zwischen Januar und März 2025 erstmals in einem entwicklungspädiatrischen Zentrum untersucht wurden. Häufigster Befund war eine expressive Sprachverzögerung.")}</p>
<p>{T("Differences between eastern and western centres were imprecise once other factors were taken into account.","Doğudaki ve batıdaki merkezler arasındaki farklar, diğer etkenler hesaba katıldığında kesin değildi.","Unterschiede zwischen östlichen und westlichen Zentren waren nach Berücksichtigung anderer Faktoren nicht eindeutig.")}</p>
<p class="links"><a href="https://doi.org/10.1136/bmjpo-2026-005365">{T("Read the paper in BMJ Paediatrics Open","Makaleyi BMJ Paediatrics Open’da okuyun","Artikel in BMJ Paediatrics Open lesen")}</a></p></div>
<div>{bars(T("Children with a medical risk factor","Tıbbi risk etkeni olan çocuklar","Kinder mit medizinischem Risikofaktor"),69.8,32.3)}{bars(T("Children with expressive language delay","İfade edici dil gecikmesi olan çocuklar","Kinder mit expressiver Sprachverzögerung"),20.4,64.9)}<p class="s cap">{CAP}</p></div></div>
<h3>{T("Ongoing work","Süren çalışmalar","Laufende Arbeiten")}</h3>{rows(ONGO)}
<h3>{T("Methods","Yöntemler","Methoden")}</h3>
<p class="m">{T("Multicentre study coordination, protocol development and clinical database management. Cross-sectional, retrospective and longitudinal designs, standardized neurodevelopmental assessment and statistical analysis in SPSS.",
"Çok merkezli çalışma koordinasyonu, protokol geliştirme ve klinik veri tabanı yönetimi. Kesitsel, geriye dönük ve uzunlamasına tasarımlar, standart nörogelişimsel değerlendirme ve SPSS ile istatistiksel analiz.",
"Koordination multizentrischer Studien, Protokollentwicklung und Management klinischer Datenbanken. Querschnitts-, retrospektive und Längsschnittdesigns, standardisierte Entwicklungsdiagnostik und statistische Auswertung mit SPSS.")}</p>
</div></section>

<section id="publications"><div class="w">
<h2 class="pt">{T("Publications","Yayınlar","Publikationen")}</h2>
<p class="lead">{T("Sixteen published peer-reviewed papers, five as first author. Papers from 2014 to 2018 appear under the surname Özgürler.","On altı yayımlanmış hakemli makale, beşinde ilk yazar. 2014–2018 arasındaki yayınlar Özgürler soyadıyla yer alır.","Sechzehn veröffentlichte begutachtete Arbeiten, fünf als Erstautorin. Publikationen von 2014 bis 2018 erschienen unter dem Nachnamen Özgürler.")} <a href="https://orcid.org/0000-0002-4624-1382">ORCID</a></p>
<div class="filt" role="group"><button id="f-all" type="button" aria-pressed="true">{T("All papers","Tüm makaleler","Alle Arbeiten")}</button><button id="f-first" type="button" aria-pressed="false">{T("First author only","Yalnızca ilk yazar","Nur Erstautorin")}</button></div>
<div class="yr"><h3>{T("In press","Baskıda","Im Druck")}</h3><ol class="pl"><li class="first"><span class="t">Early cognitive trajectories in children with 22q11.2 deletion syndrome: a retrospective longitudinal study</span>{FA}<p>{F}, et al.</p><p><i>Cognitive and Behavioral Neurology</i>, {T("accepted November 2026","Kasım 2026’da kabul edildi","angenommen im November 2026")}</p></li></ol></div>
{years()}
</div></section>

<section id="cv"><div class="w">
<h2 class="pt">{T("Curriculum vitae","Özgeçmiş","Lebenslauf")}</h2>
<h3>{T("Education","Eğitim","Ausbildung")}</h3>{rows(EDU)}
<h3>{T("Professional experience","Mesleki deneyim","Berufserfahrung")}</h3>{rows(EXP)}
<h3>{T("Licensure and qualifications","Ruhsat ve uzmanlık belgeleri","Zulassung und Qualifikationen")}</h3>{rows(QUAL)}
<h3>{T("Certifications and training","Sertifikalar ve eğitimler","Zertifikate und Fortbildungen")}</h3>{rows(CERT)}
<h3>{T("Award","Ödül","Auszeichnung")}</h3>{rows(AWARD)}
<h3>{T("Theses","Tezler","Abschlussarbeiten")}</h3>{rows(THES)}
<h3>{T("Professional memberships","Mesleki üyelikler","Mitgliedschaften")}</h3>{rows(MEM)}
<h3>{T("Languages","Diller","Sprachen")}</h3>{rows(LANG)}
</div></section>

<section id="contact"><div class="w">
<h2 class="pt">{T("Contact","İletişim","Kontakt")}</h2>
<dl class="rows">
<div><dt>{T("Email","E-posta","E-Mail")}</dt><dd><a href="mailto:fundaakpinar@hacettepe.edu.tr">fundaakpinar@hacettepe.edu.tr</a><p>{T("For research, collaboration and academic enquiries.","Araştırma, iş birliği ve akademik konular için.","Für Forschung, Zusammenarbeit und akademische Anfragen.")}</p></dd></div>
<div><dt>{T("Hospital","Hastane","Klinik")}</dt><dd>{T("Department of Developmental Pediatrics, Ankara Bilkent City Hospital","Gelişimsel Pediatri Kliniği, Ankara Bilkent Şehir Hastanesi","Klinik für Entwicklungspädiatrie, Ankara Bilkent City Hospital")}<p>{T("Appointments are made through the hospital.","Randevular hastane üzerinden alınır.","Termine werden über das Krankenhaus vergeben.")}</p></dd></div>
<div><dt>{T("Profiles","Profiller","Profile")}</dt><dd><a href="https://orcid.org/0000-0002-4624-1382">ORCID 0000-0002-4624-1382</a><br><a href="https://tr.linkedin.com/in/funda-akpinar">LinkedIn</a></dd></div></dl>
</div></section>
</main>
<footer><div class="w"><p>{T("Information on this site does not replace a medical examination. Last updated 31 December 2026.","Bu sitedeki bilgiler muayenenin yerini tutmaz. Son güncelleme: 31 Aralık 2026.","Die Informationen auf dieser Website ersetzen keine ärztliche Untersuchung. Zuletzt aktualisiert am 31. Dezember 2026.")}</p></div></footer>
<script>{{const r=document.documentElement,V=['home','research','publications','cv','contact'],$=i=>document.getElementById(i);
for(const a of document.querySelectorAll('.lang a'))a.addEventListener('click',()=>{{a.hash=location.hash}});
const route=()=>{{let h=location.hash.slice(1);if(!V.includes(h))h='home';for(const v of V)$(v).classList.toggle('on',v===h);for(const a of document.querySelectorAll('nav a'))a.hash==='#'+h?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current');scrollTo(0,0)}};
const fb=f=>{{$('publications').classList.toggle('fo',f);$('f-all').setAttribute('aria-pressed',!f);$('f-first').setAttribute('aria-pressed',f)}};$('f-all').onclick=()=>fb(false);$('f-first').onclick=()=>fb(true);
r.classList.add('js');addEventListener('hashchange',route);route()}}</script>
</body></html>'''
OUT=os.path.join(HERE,'..',PATH[L].strip('/'))
os.makedirs(OUT,exist_ok=True)
open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(html)
print(len(html))

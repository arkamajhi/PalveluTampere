# -*- coding: utf-8 -*-
import json,os,shutil,zlib,html
BASE="https://palvelutampere.fi"
OUT="/mnt/user-data/outputs/palvelu-tampere-site"
TEL="+358 44 931 8824";TELH="tel:+358449318824";MAIL="tyozyoy@gmail.com";LAST="2026-12-14"
FQ=json.load(open('/tmp/w/fq.json'))
TRACK='''<script type="text/javascript">
    (function(c,l,a,r,i,t,y){
        c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
        t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
        y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
    })(window, document, "clarity", "script", "z696t964r8");
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-45RFTEKZB6"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','G-45RFTEKZB6');</script>'''
# ---------- areas
TOWNS=[("tampere","Tampere","Hervanta, Kaleva, Pispala, Tammela, Lielahti, Koivistonkylä"),("nokia","Nokia","Nokian keskusta, Siuro, Tottijärvi, Linnavuori"),("pirkkala","Pirkkala","Vanttila, Pirkkalan keskusta, Linnakallio"),("kangasala","Kangasala","Kangasalan keskusta, Suinula, Vatiala, Ruutana"),("lempaala","Lempäälä","Lempäälän keskusta, Sääksjärvi, Hakkari, Kuokkala"),("ylojarvi","Ylöjärvi","Ylöjärven keskusta, Soppeenmäki, Metsäkylä, Siivikkala"),("orivesi","Orivesi","Oriveden keskusta, Eräjärvi, Järvenkylä"),("valkeakoski","Valkeakoski","Valkeakosken keskusta, Sääksmäki, Tarttila"),("vesilahti","Vesilahti","Vesilahden keskusta, Narva"),("palkane","Pälkäne","Pälkäneen keskusta, Luopioinen"),("akaa","Akaa","Toijala, Viiala, Kylmäkoski")]
DIST=[("hervanta","Hervanta","Hervannan keskusta, Hervantajärvi, Vuores"),("kaleva","Kaleva",None),("pispala","Pispala","Ylä-Pispala, Ala-Pispala, Pyynikki"),("tammela","Tammela","Tammelantori, Tammelan Puistotori"),("lielahti","Lielahti",None),("koivistonkyla","Koivistonkylä",None),("linnainmaa","Linnainmaa",None),("messukyla","Messukylä",None),("lentavanniemi","Lentävänniemi",None),("harmala","Härmälä",None)]
AR={}
for i,n,h in TOWNS:AR[i]=dict(id=i,name=n,kind="t",h={"fi":h,"en":h})
for i,n,h in DIST:AR[i]=dict(id=i,name=n,kind="d",h={"fi":h or n+" ja lähikadut","en":h or n+" and nearby streets"})
TOWNIDS=[t[0] for t in TOWNS];DISTIDS=[d[0] for d in DIST]
# ---------- sizes
SZ={"studio":("Yksiö","Studio","30–40 m²","150–200 €","3–4 h","Täydellinen perusloppusiivous kaikista tiloista.","Complete basic move-out cleaning of all spaces."),
"two":("Kaksio","2 rooms","50–70 m²","200–300 €","4–6 h","Perusteellinen siivous sisältäen uunin ja jääkaapin.","Thorough cleaning including the oven and fridge."),
"three":("Kolmio","3 rooms","70–90 m²","300–400 €","6–8 h","Kattava siivous kaikista tiloista.","Comprehensive cleaning of all spaces."),
"four":("Nelonen+","4+ rooms","90 m²+","400–550 €","8+ h","Erittäin perusteellinen siivous suurille asunnoille.","Extra-thorough cleaning for large homes.")}
# ---------- services
def S(id,t,pm,fs,fn,fi_intro,fi_pts,es,en_,en_intro,en_pts,sq,dist=False):
    return dict(id=id,t=t,pm=pm,dist=dist,fi=dict(slug=fs,name=fn,intro=fi_intro,pts=fi_pts,sq=sq[0]),en=dict(slug=es,name=en_,intro=en_intro,pts=en_pts,sq=sq[1]))
SV=[
S("moving","m","hourly","muuttopalvelu","Muuttopalvelu","Ammattimaiset muuttomiehet ja muuttoauto: kanto, kuljetus ja suojaus samalla kertaa. Hinta perustuu käytettyyn aikaan, joten maksat vain tarvitsemastasi työstä.",["Muuttoauto ja muuttomiehet samassa paketissa","Selkeä tuntihinta ilman yllätyksiä","Huolellinen kanto ja suojaus"],"moving-service","Moving service","Professional movers and a moving truck: carrying, transport and protection in one booking. The price follows the time used, so you only pay for the work you need.",["Truck and movers in one package","Clear hourly rate with no surprises","Careful carrying and protection"],
 ([["Voinko varata vain kuljetuksen ilman kantoapua?","Kerro tarpeesi tarjouspyynnössä, niin sovimme sopivan palvelun ja miehityksen."],["Mitä tapahtuu, jos muutto kestää arvioitua pidempään?","Hinta perustuu käytettyyn aikaan. Siksi arvioimme ajan huolella etukäteen ja kerromme, mikä vaikuttaa kestoon."]],[["Can I book transport only, without carrying help?","Tell us what you need in your request and we will agree on the right service and crew."],["What if the move takes longer than estimated?","The price follows the time used. That is why we estimate the time carefully in advance and tell you what affects the duration."]]),True),
S("help","m","hourly","muuttoapu","Muuttoapu","Tarvitsetko apua raskaaseen kantamiseen tai koko muuttoon? Muuttoapu sopii myös osittaiseen muuttoon, jossa pakkaat itse ja me hoidamme kantamisen ja kuljetuksen.",["Sopii koko muuttoon tai vain raskaisiin tavaroihin","Muuttomiehet ja auto mukana","Nopea aloitus sovittuna aikana"],"moving-help","Moving help","Need a hand with heavy lifting or the whole move? Moving help also suits a partial move where you pack and we handle the carrying and transport.",["Suits a full move or just the heavy items","Movers and truck included","Quick start at the agreed time"],
 ([["Riittääkö muuttoapuun kaksi miestä?","Useimpiin kotimuuttoihin riittää kaksi muuttomiestä. Raskaisiin tavaroihin ja hissittömiin taloihin suosittelemme kolmea."],["Voinko tilata muuttoavun vain sohvan ja vaatekaapin siirtoon?","Kyllä. Kerro tavarat ja osoitteet, niin arvioimme tarvittavan ajan."]],[["Are two people enough for moving help?","Two movers are enough for most home moves. For heavy items and buildings without a lift we recommend three."],["Can I book help just for moving a sofa and a wardrobe?","Yes. Tell us the items and addresses and we will estimate the time needed."]]),False),
S("home","m","hourly","kotimuutto","Kotimuutto","Kotimuutto yksiöstä omakotitaloon: huolellinen kanto, kuljetus ja huonekalujen suojaus. Kerro huoneistosta ja kerroksista, niin arvioimme tarvittavan miehityksen.",["Yksiöstä omakotitaloon","Huonekalujen ja herkkien tavaroiden suojaus","Voit yhdistää muuton ja muuttosiivouksen"],"home-moving","Home moving","Home moving from a studio to a detached house: careful carrying, transport and furniture protection. Tell us about the home and floors and we will estimate the crew needed.",["From a studio to a detached house","Protection for furniture and fragile items","Combine moving with move-out cleaning"],
 ([["Mitä kotimuuttoon kannattaa kertoa tarjousta pyydettäessä?","Osoitteet, kerrokset, hissi, huoneiden määrä, erikoistavarat ja haluttu päivämäärä."],["Hoidatteko myös huonekalujen purkamisen ja kokoamisen?","Kysy tarvitsemastasi lisäpalvelusta tarjousta pyytäessäsi, niin sovimme sisällön etukäteen."]],[["What should I tell you when asking for a home-moving quote?","Addresses, floors, lift, number of rooms, special items and your preferred date."],["Do you also take apart and assemble furniture?","Ask about any extra service when you request a quote and we will agree the scope in advance."]]),False),
S("student","m","hourly","opiskelijamuutto","Opiskelijamuutto","Pieni asunto ja vähän tavaraa? Tuntihinnoittelu sopii opiskelijamuuttoon, koska maksat vain käytetystä ajasta. Kuljetamme laatikot, pyörät ja huonekalut asunnosta toiseen.",["Sopii pieniin yksiömuuttoihin","Maksat vain käytetyn ajan","Laatikot, pyörät ja huonekalut yhdellä kertaa"],"student-moving","Student moving","A small flat and not much stuff? Hourly pricing suits student moves because you only pay for the time used. We carry boxes, bikes and furniture from one home to the next.",["Suits small studio moves","You only pay for time used","Boxes, bikes and furniture in one trip"],
 ([["Kannattaako opiskelijan tilata muuttomiehet?","Jos tavaroita on vähän, tuntihinta voi olla edullinen tapa saada muutto tehtyä nopeasti ilman omia kantoapuja."],["Voiko muuttosiivouksen tilata samalla?","Kyllä. Yksiön muuttosiivouksen hinta on 150–200 €."]],[["Is it worth a student hiring movers?","With few belongings the hourly rate can be an affordable way to get the move done quickly without asking friends."],["Can I order move-out cleaning at the same time?","Yes. Studio move-out cleaning costs €150–200."]]),False),
S("office","m","hourly","toimistomuutto","Toimistomuutto","Toimiston tai liiketilan muutto sujuu suunnitellusti: huonekalujen, laatikoiden ja kalusteiden kanto ja kuljetus. Kerro tilan koko ja aikataulu, niin sovimme käytännön järjestelyt.",["Toimistokalusteiden ja laatikoiden kuljetus","Suunniteltu aikataulu, jotta työ ei keskeydy turhaan","Muuttosiivous samaan aikaan"],"office-moving","Office moving","An office or business premises move goes smoothly with planning: carrying and transporting furniture, boxes and fittings. Tell us the size of the space and your schedule and we will agree the practicalities.",["Transport of office furniture and boxes","A planned schedule to keep downtime short","Move-out cleaning at the same time"],
 ([["Voiko toimistomuuton tehdä viikonloppuna?","Kysy vapaat ajat soittamalla, niin sovimme aikataulun yrityksesi tarpeiden mukaan."],["Miten hinta määräytyy toimistomuutossa?","Tuntihinnat ovat 120 €/h (2 miestä + auto) ja 150 €/h (3 miestä + auto). Tarjouksessa arvioimme työn määrän."]],[["Can an office move happen at the weekend?","Call to ask about availability and we will plan the schedule around your business."],["How is an office move priced?","Hourly rates are €120/h (2 movers + truck) and €150/h (3 movers + truck). The quote estimates the amount of work."]]),False),
S("cleaning","c","table","muuttosiivous","Muuttosiivous","Muuttosiivous ja loppusiivous: siivoamme asunnon luovutuskuntoon, kun muutat pois. Hinta määräytyy asunnon koon mukaan.",["Hinta asunnon koon mukaan","Tavoitteena tarkastuskelpoinen lopputulos","Voit tilata muuton ja siivouksen yhdessä"],"move-out-cleaning","Move-out cleaning","Move-out and end-of-tenancy cleaning: we clean your home ready for handover when you move out. The price depends on the size of the home.",["Price by home size","An inspection-ready result is the goal","Book moving and cleaning together"],
 ([["Kuinka tarkasti asunto siivotaan?","Siivoamme keittiön, kylpyhuoneen, WC:n, lattiat, ikkunat ja ovet. Kaksion siivoukseen kuuluvat myös uuni ja jääkaappi."],["Voinko pyytää tarjouksen kuvien perusteella?","Kyllä, kuvat auttavat arvioimaan työn määrän ja sopimaan hinnan oikein."]],[["How thoroughly is the home cleaned?","We clean the kitchen, bathroom, toilet, floors, windows and doors. A two-room flat also includes the oven and fridge."],["Can I request a quote based on photos?","Yes, photos help us estimate the work and agree the right price."]]),True),
S("final","c","table","loppusiivous","Loppusiivous","Loppusiivous on asunnon perusteellinen siivous ennen avainten luovutusta. Siivoamme keittiön, kylpyhuoneen, lattiat, ikkunat ja muut tilat.",["Luovutussiivous vuokra- ja omistusasunnoista","Kaikki tilat: keittiö, kylpyhuone, lattiat ja ikkunat","Sovitaan hinta etukäteen"],"end-of-tenancy-cleaning","End-of-tenancy cleaning","End-of-tenancy cleaning is a thorough cleaning of your home before key handover. We clean the kitchen, bathroom, floors, windows and other spaces.",["Handover cleaning for rented and owned homes","All spaces: kitchen, bathroom, floors and windows","Price agreed in advance"],
 ([["Onko loppusiivous sama asia kuin muuttosiivous?","Käytännössä kyllä. Molemmilla tarkoitetaan asunnon perusteellista siivousta ennen luovutusta."],["Mitä jos vuokranantajalla on omat siivousvaatimukset?","Kerro vaatimukset ennen siivousta, niin otamme ne huomioon."]],[["Is end-of-tenancy cleaning the same as move-out cleaning?","In practice yes. Both mean a thorough cleaning of the home before handover."],["What if my landlord has their own cleaning requirements?","Tell us the requirements before the cleaning and we will take them into account."]]),False)]
for k in ["studio","two","three","four"]:
    f,e,m2,pr,du,df,de=SZ[k]
    fs={"studio":"yksion-muuttosiivous","two":"kaksion-muuttosiivous","three":"kolmion-muuttosiivous","four":"nelosen-muuttosiivous"}[k]
    es={"studio":"studio-move-out-cleaning","two":"2-room-move-out-cleaning","three":"3-room-move-out-cleaning","four":"4-room-move-out-cleaning"}[k]
    fn={"studio":"Yksiön muuttosiivous","two":"Kaksion muuttosiivous","three":"Kolmion muuttosiivous","four":"Nelosen muuttosiivous"}[k]
    en_={"studio":"Studio move-out cleaning","two":"2-room move-out cleaning","three":"3-room move-out cleaning","four":"4+ room move-out cleaning"}[k]
    SV.append(S(k,"c","size:"+k,fs,fn,f"{fn} ({m2}): {df} Hinta {pr}, keskimääräinen kesto {du}.",["Hinta "+pr,"Keskimääräinen kesto "+du,"Tarkastuskelpoinen lopputulos"],es,en_,f"{en_} ({m2}): {de} Price {pr.replace(' €','').join(['€',''])}, average duration {du}.",["Price €"+pr.replace(" €",""),"Average duration "+du,"Inspection-ready result"],
      ([[f"Paljonko {fn.lower()} maksaa?",f"{fn} ({m2}) maksaa {pr}. Lopullinen hinta sovitaan kohteen mukaan."],[f"Kauanko {fn.lower()} kestää?",f"Keskimäärin {du}."]],[[f"How much does {en_.lower()} cost?",f"{en_} ({m2}) costs €{pr.replace(' €','')}. The final price is agreed per property."],[f"How long does {en_.lower()} take?",f"On average {du}."]]),False))
SV.append(S("house","c","quote","omakotitalon-muuttosiivous","Omakotitalon muuttosiivous","Omakotitalon, rivitalon ja suuren asunnon muuttosiivous hinnoitellaan kohteen mukaan. Kerro neliöt ja kerrokset, niin teemme tarjouksen.",["Hinta kohteen mukaan","Omakotitalot, rivitalot ja suuret asunnot","Tarjous nopeasti"],"house-move-out-cleaning","House move-out cleaning","Move-out cleaning for detached houses, terraced houses and large homes is priced per property. Tell us the area and floors and we will make a quote.",["Priced per property","Detached houses, terraced houses and large homes","Fast quote"],
 ([["Miten omakotitalon siivous hinnoitellaan?","Hinta sovitaan kohteen koon, kerrosten ja kunnon mukaan. Yli 90 m²:n asunnoissa viitteenä on 400–550 €."],["Siivotaanko myös kellari, sauna ja varasto?","Kerro tilat tarjouspyynnössä, niin sovimme siivouksen sisällön."]],[["How is house cleaning priced?","The price depends on size, floors and condition. For homes over 90 m² a rough guide is €400–550."],["Are the basement, sauna and storage cleaned too?","List the spaces in your request and we will agree the scope."]]),False))
SVD={s["id"]:s for s in SV}
# ---------- labels
W={"fi":dict(home="Etusivu",mv="Muutto",cl="Siivous",ar="Alueet",pr="Hinnat",faq="UKK",ct="Yhteystiedot",call="Soita",quote="Pyydä tarjous",
 inc="Mitä hintaan kuuluu",how="Näin se etenee",chk_m="Muuttolista",chk_c="Siivouslista ennen luovutusta",why="Miksi Palvelu Tampere?",oth="Muut palvelut alueella",near="Sama palvelu lähialueilla",svcs="Palvelumme",pk="Palvelualueet",size="Asunnon koko",price="Hinta",dur="Kesto",incl="Sisältö",note="Hinnat ovat suuntaa antavia. Lopullinen hinta sovitaan kohteen mukaan.",
 h2n="€ / tunti",two="2 muuttomiestä + muuttoauto",twod="Kanto, kuljetus ja suojaus",thr="3 muuttomiestä + muuttoauto",thrd="Isommat kodit ja kohteet",quoteb="Hinta sovitaan kohteen mukaan",quoted="Soita tai täytä lomake, niin teemme tarjouksen.",
 f=dict(name="Nimi",ph="Puhelin",em="Sähköposti",sv="Palvelu",ar="Alue",dt="Päivämäärä",ms="Viesti (osoite, kerros, hissi, asunnon koko)",go="Lähetä tarjouspyyntö",ttl="Pyydä tarjous",sub="Soitamme tai vastaamme pian."),
 tag="Muutto ja siivous Tampereella ja Pirkanmaalla",in_="",all="Kaikki",full="Koko hinnasto"),
"en":dict(home="Home",mv="Moving",cl="Cleaning",ar="Areas",pr="Prices",faq="FAQ",ct="Contact",call="Call",quote="Get a quote",
 inc="What’s included",how="How it works",chk_m="Moving checklist",chk_c="Checklist before handover",why="Why Palvelu Tampere?",oth="Other services in",near="Same service nearby",svcs="Our services",pk="Service areas",size="Home size",price="Price",dur="Duration",incl="Includes",note="Prices are indicative. The final price is agreed based on the property.",
 h2n="€ / hour",two="2 movers + moving truck",twod="Carrying, transport and protection",thr="3 movers + moving truck",thrd="Larger homes and sites",quoteb="Price agreed per property",quoted="Call or fill in the form and we will make a quote.",
 f=dict(name="Name",ph="Phone",em="Email",sv="Service",ar="Area",dt="Date",ms="Message (address, floor, lift, home size)",go="Send quote request",ttl="Get a quote",sub="We will call or reply shortly."),
 tag="Moving and cleaning in Tampere and Pirkanmaa",in_="in ",all="All",full="Full price list")}
INC={"fi":{"m":["Muuttoauto ja kuljettaja","Tavaroiden kanto ja kuljetus","Huonekalujen ja herkkien tavaroiden suojaus","Lastaus ja purku"],"c":["Keittiö, kaapit ja kodinkoneet","Kylpyhuone, WC ja suihku","Lattiat, ikkunat ja ovet","Tarkastuskelpoinen lopputulos"]},
"en":{"m":["Moving truck and driver","Carrying and transport of your belongings","Protection of furniture and fragile items","Loading and unloading"],"c":["Kitchen, cabinets and appliances","Bathroom, toilet and shower","Floors, windows and doors","Inspection-ready result"]}}
HOW={"fi":{"m":["Soita tai täytä tarjouspyyntö","Kerro osoite, kerrokset, hissi ja ajankohta","Sovimme hinnan etukäteen","Muuttomiehet ja auto saapuvat sovittuna aikana"],"c":["Kerro asunnon koko ja osoite","Saat hinnan ja sovimme ajan","Siivoamme kaikki tilat","Luovutat asunnon rauhassa"]},
"en":{"m":["Call or fill in the quote request","Tell us the address, floors, lift and date","We agree the price in advance","Movers and truck arrive at the agreed time"],"c":["Tell us the home size and address","You get a price and we agree a time","We clean every space","You hand over the home stress-free"]}}
CHK={"fi":{"m":["Pakkaa laatikot ja merkitse ne huoneittain","Tyhjennä ja sulata jääkaappi ja pakastin","Pakkaa herkät esineet erikseen","Varaa pysäköintipaikka muuttoautolle","Tee muuttoilmoitus ja sovi avainten luovutus"],"c":["Tyhjennä asunto ja kaapit","Sulata jääkaappi ja pakastin","Tarkista taloyhtiön tai vuokranantajan vaatimukset","Sovi avainten luovutus"]},
"en":{"m":["Pack boxes and label them by room","Empty and defrost the fridge and freezer","Pack fragile items separately","Reserve a parking space for the truck","Update your address and arrange the key handover"],"c":["Empty the home and cabinets","Defrost the fridge and freezer","Check your landlord’s or housing company’s requirements","Arrange the key handover"]}}
LOC={"fi":{"m":["Palvelemme aluetta {a}: {h}. Muuttoauto ja muuttomiehet saapuvat sovittuun aikaan, ja hinta sovitaan etukäteen.","Tunnemme alueen {a} ({h}) ja osaamme varata sopivan ajan ja auton paikalle. Kerro osoite ja kerrokset, niin arvioimme työn.","{a} ja lähialueet, kuten {h}, kuuluvat palvelualueeseemme. Soita tai täytä lomake, niin sovimme muuton helposti."],
"c":["Siivoamme kohteita alueella {a}: {h}. Kerro asunnon koko ja luovutuspäivä, niin sovimme ajan ja hinnan.","Teemme siivouksia alueella {a} ({h}) niin, että luovutus sujuu. Pyydä tarjous puhelimella tai lomakkeella.","{a} ja lähialueet, kuten {h}, kuuluvat palvelualueeseemme. Kerro kohde, niin saat tarjouksen."]},
"en":{"m":["We serve {a}: {h}. The truck and movers arrive at the agreed time and the price is agreed in advance.","We know {a} ({h}) and can book the right time and truck. Tell us the address and floors and we will estimate the job.","{a} and nearby areas such as {h} are part of our service area. Call or fill in the form and we will arrange the move easily."],
"c":["We clean properties in {a}: {h}. Tell us the home size and handover date and we will agree the time and price.","We clean in {a} ({h}) so that your handover goes smoothly. Ask for a quote by phone or form.","{a} and nearby areas such as {h} are part of our service area. Tell us about the property and get a quote."]}}
# ---------- paths
STATIC={"prices":("hinnat/","prices/"),"areas":("palvelualueet/","service-areas/"),"faq":("ukk/","faq/"),"contact":("yhteystiedot/","contact/"),"thanks":("kiitos/","thank-you/")}
def P(l,key):
    pre="en/" if l=="en" else ""
    if key[0]=="home":return pre
    if key[0]=="svc":return pre+SVD[key[1]][l]["slug"]+("-"+key[2] if len(key)>2 else "")+"/"
    return pre+STATIC[key[0]][0 if l=="fi" else 1]
def rel(cur,tgt):
    d=cur.count("/");r=("../"*d) or "./";return r+tgt
def link(l,cur,key,text,cls=""):
    return f'<a{" class=%s"%cls if cls else ""} href="{rel(cur,P(l,key))}">{text}</a>'
def esc(s):return html.escape(s,quote=True)
def sname(l,sid,aid=None):
    n=SVD[sid][l]["name"];
    if not aid:return n
    a=AR[aid]["name"];return f"{n} {a}" if l=="fi" else f"{n} in {a}"
def pricetext(l,s):
    pm=s["pm"]
    if pm=="hourly":return "Hinta 120 €/h (2 muuttomiestä + auto) tai 150 €/h (3 muuttomiestä)." if l=="fi" else "Price €120/h (2 movers + truck) or €150/h (3 movers)."
    if pm=="table":return "Hinta 150–550 € asunnon koon mukaan." if l=="fi" else "Price €150–550 depending on home size."
    if pm.startswith("size:"):
        z=SZ[pm[5:]];return f"Hinta {z[3]}." if l=="fi" else f"Price €{z[3].replace(' €','')}."
    return "Tarjous kohteen mukaan." if l=="fi" else "Quote per property."
def price_block(l,cur,s):
    w=W[l];pm=s["pm"]
    if pm=="hourly":return f'<div class="grid"><div class="card"><h3>{w["two"]}</h3><div class="price">120 €<small> /h</small></div><p>{w["twod"]}</p></div><div class="card"><h3>{w["thr"]}</h3><div class="price">150 €<small> /h</small></div><p>{w["thrd"]}</p></div></div>'
    if pm=="table":return table(l)
    if pm.startswith("size:"):
        z=SZ[pm[5:]];i=0 if l=="fi" else 1
        return f'<div class="card"><h3>{z[i]} · {z[2]}</h3><div class="price">{z[3]}</div><p><b>{w["dur"]}:</b> {z[4]}</p><p>{z[5+i]}</p></div><p>{link(l,cur,("prices",),w["full"]+" →")}</p>'
    return f'<div class="card"><h3>{w["quoteb"]}</h3><p>{w["quoted"]}</p><p>{link(l,cur,("prices",),w["full"]+" →")}</p></div>'
def table(l):
    w=W[l];i=0 if l=="fi" else 1
    rows="".join(f'<tr><td><b>{z[i]}</b><br><small>{z[2]}</small></td><td><b>{z[3]}</b></td><td>{z[4]}</td><td>{z[5+i]}</td></tr>' for z in SZ.values())
    return f'<div class="tw"><table><tr><th>{w["size"]}</th><th>{w["price"]}</th><th>{w["dur"]}</th><th>{w["incl"]}</th></tr>{rows}</table></div><p><small>{w["note"]}</small></p>'
def ul(a):return '<ul class="ck">'+"".join(f"<li>{x}</li>" for x in a)+"</ul>"
def faq_html(items):return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items)
def areaq(l,t,a,h):
    if l=="fi":return ([[f"Palveletteko alueella {a} ja lähialueilla?",f"Kyllä. Teemme muuttoja alueella {a}, esimerkiksi {h}, sekä lähialueilla."],[f"Paljonko muutto alueella {a} maksaa?","Kahdella muuttomiehellä ja autolla 120 €/h ja kolmella 150 €/h. Hinta sovitaan etukäteen."]] if t=="m" else [[f"Tarjoatteko muuttosiivousta alueella {a}?",f"Kyllä. Siivoamme asuntoja ja taloja alueella {a}, esimerkiksi {h}."],[f"Paljonko muuttosiivous alueella {a} maksaa?","Yksiö 150–200 €, kaksio 200–300 €, kolmio 300–400 € ja nelonen+ 400–550 €. Lopullinen hinta sovitaan kohteen mukaan."]])
    return ([[f"Do you serve {a} and nearby areas?",f"Yes. We do moves in {a}, for example {h}, and nearby areas."],[f"How much does moving in {a} cost?","With two movers and a truck €120/h, with three €150/h. The price is agreed in advance."]] if t=="m" else [[f"Do you offer move-out cleaning in {a}?",f"Yes. We clean flats and houses in {a}, for example {h}."],[f"How much does move-out cleaning in {a} cost?","Studio €150–200, 2 rooms €200–300, 3 rooms €300–400 and 4+ rooms €400–550. The final price is agreed per property."]])
def pick(l,t,key,n=7):
    L=FQ[l][t];o=zlib.crc32(("/".join(key)).encode())%len(L);return [L[(o+i)%len(L)] for i in range(n)]
def form(l,cur,default_sid,aid):
    w=W[l]["f"];thanks=BASE+"/"+P(l,("thanks",))
    ops="".join(f'<option value="{esc(SVD[s]["fi" if l=="fi" else "en"]["name"])}"{" selected" if s==default_sid else ""}>{SVD[s][l]["name"]}</option>' for s in SVD)
    ar="".join(f'<option{" selected" if a==aid else ""}>{AR[a]["name"]}</option>' for a in AR)
    return f'''<h2 id="form">{w["ttl"]}</h2><p>{w["sub"]} <a href="{TELH}">{TEL}</a></p><form action="https://formsubmit.co/{MAIL}" method="POST"><input type="hidden" name="_subject" value="Tarjouspyyntö / Quote request – palvelutampere.fi"><input type="hidden" name="_captcha" value="false"><input type="hidden" name="_next" value="{thanks}"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off"><input type="hidden" name="page" value="{esc(cur)}"><div><label for="n">{w["name"]}</label><input id="n" name="name" required autocomplete="name"></div><div><label for="p">{w["ph"]}</label><input id="p" name="phone" type="tel" required autocomplete="tel"></div><div><label for="e">{w["em"]}</label><input id="e" name="email" type="email" autocomplete="email"></div><div><label for="d">{w["dt"]}</label><input id="d" name="date" type="date"></div><div><label for="s">{w["sv"]}</label><select id="s" name="service">{ops}</select></div><div><label for="a">{w["ar"]}</label><select id="a" name="area">{ar}</select></div><div class="f"><label for="m">{w["ms"]}</label><textarea id="m" name="message" rows="4"></textarea></div><div class="f"><button class="btn" type="submit">{w["go"]}</button></div></form>'''
# ---------- layout
def layout(l,cur,key,title,desc,body,crumbs,extra_ld=None,faqs=None,noindex=False):
    w=W[l];other="en" if l=="fi" else "fi"
    can=BASE+"/"+cur
    links=f'<link rel="canonical" href="{can}"><link rel="alternate" hreflang="fi" href="{BASE}/{P("fi",key)}"><link rel="alternate" hreflang="en" href="{BASE}/{P("en",key)}"><link rel="alternate" hreflang="x-default" href="{BASE}/{P("fi",key)}">' if not noindex else ""
    g=[{"@type":"MovingCompany","@id":BASE+"/#org","name":"Palvelu Tampere","url":BASE+"/","telephone":TEL,"email":MAIL,"taxID":"3549202-5","areaServed":[AR[t]["name"] for t in TOWNIDS],"inLanguage":["fi","en"]}]
    if crumbs:g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+"/"+p} for i,(n,p) in enumerate(crumbs)]})
    if extra_ld:g.append(extra_ld)
    if faqs:g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    ld=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
    nav="".join(f'<a href="{rel(cur,P(l,k))}">{t}</a>' for k,t in [(("home",),w["home"]),(("svc","moving"),w["mv"]),(("svc","cleaning"),w["cl"]),(("areas",),w["ar"]),(("prices",),w["pr"]),(("faq",),w["faq"]),(("contact",),w["ct"])])
    fsv="".join(f'<a href="{rel(cur,P(l,("svc",s)))}">{SVD[s][l]["name"]}</a>' for s in SVD)
    far="".join(f'<a href="{rel(cur,P(l,("svc","moving",t)))}">{AR[t]["name"]}</a>' for t in TOWNIDS)
    bc=""
    if crumbs:bc='<nav class="w crumb" aria-label="breadcrumb">'+" › ".join(f'<a href="{rel(cur,p)}">{n}</a>' if i<len(crumbs)-1 else n for i,(n,p) in enumerate(crumbs))+"</nav>"
    return f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8">
{TRACK}
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{"noindex,follow" if noindex else "index,follow,max-image-preview:large"}">{links}
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{can}"><meta property="og:site_name" content="Palvelu Tampere"><meta property="og:locale" content="{"fi_FI" if l=="fi" else "en_US"}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 100 100%27%3E%3Ctext y=%2780%27 font-size=%2780%27%3E%F0%9F%9A%9A%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{rel(cur,"assets/style.css")}"><script type="application/ld+json">{ld}</script></head>
<body><header><div class="w"><a class="logo" href="{rel(cur,P(l,("home",)))}"><b>PT</b>Palvelu Tampere</a><nav>{nav}<a class="lang" href="{rel(cur,P(other,key))}" hreflang="{other}">{other.upper()}</a><a class="btn sm" href="{TELH}">☎ {TEL}</a></nav></div></header>
{bc}<main>{body}</main>
<footer><div class="w"><div class="fg"><div><b>Palvelu Tampere</b><br>{w["tag"]}<br><a href="{TELH}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a><br>Y-tunnus 3549202-5</div><div><b>{w["svcs"]}</b><br>{fsv}</div><div><b>{w["pk"]}</b><br>{far}</div></div><p>© 2026 Palvelu Tampere</p></div></footer>
<div class="bar"><a class="btn g" href="{TELH}">☎ {w["call"]}</a><a class="btn" href="#form">{w["quote"]}</a></div></body></html>'''
def write(path,content):
    fp=os.path.join(OUT,path,"index.html") if (path.endswith("/") or path=="") else os.path.join(OUT,path)
    os.makedirs(os.path.dirname(fp),exist_ok=True);open(fp,"w",encoding="utf-8").write(content)
PAGES=[]
def page(l,key,title,desc,body,crumbs,**kw):
    cur=P(l,key);write(cur,layout(l,cur,key,title,desc,body,crumbs,**kw))
    if not kw.get("noindex"):PAGES.append(key)
def home_crumb(l):return (W[l]["home"].replace("Etusivu","Palvelu Tampere") if False else "Palvelu Tampere",P(l,("home",)))
# ---------- service/area pages
def svc_page(l,sid,aid=None):
    s=SVD[sid];sl=s[l];w=W[l];key=("svc",sid,aid) if aid else ("svc",sid);cur=P(l,key);t=s["t"]
    h1=sname(l,sid,aid);a=AR[aid] if aid else None
    intro=sl["intro"]
    if a:
        loc=LOC[l][t][zlib.crc32((sid+aid).encode())%3].format(a=a["name"],h=a["h"][l])
        if a["kind"]=="d":loc+=(" "+a["name"]+" on osa Tamperetta." if l=="fi" else " "+a["name"]+" is part of Tampere.")
        intro=intro+" "+loc
    title=f'{h1} | Palvelu Tampere'
    desc=(f'{h1}: {sl["intro"].split(". ")[0].rstrip(".")}. {pricetext(l,s)} {w["call"]} {TEL}.')[:300]
    faqs=(areaq(l,t,a["name"],a["h"][l]) if a else [])+sl["sq"]+pick(l,t,key)
    crumbs=[home_crumb(l),(sl["name"],P(l,("svc",sid)))]
    if a:crumbs.append((h1,cur))
    elif False:pass
    body=f'<section class="hero"><div class="w"><h1>{h1}</h1><p>{intro}</p><div class="row"><a class="btn" href="#form">{w["quote"]}</a><a class="btn g" href="{TELH}">☎ {TEL}</a></div></div></section><div class="w">'
    body+=f'<h2>{w["price"]}</h2>{price_block(l,cur,s)}<h2>{w["why"]}</h2>{ul(sl["pts"])}<h2>{w["inc"]}</h2>{ul(INC[l][t])}<h2>{w["how"]}</h2>{ul(HOW[l][t])}<h2>{w["chk_m"] if t=="m" else w["chk_c"]}</h2>{ul(CHK[l][t])}'
    # internal links
    if a:
        ids=[x for x in SVD if SVD[x]["dist"] or a["kind"]=="t"]
        body+=f'<h2>{w["oth"]} {a["name"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",x,aid)))}">{SVD[x][l]["name"]} {a["name"]}</a>' for x in ids if x!=sid)+"</p>"
        pool=TOWNIDS if a["kind"]=="t" else DISTIDS
        body+=f'<h2>{w["near"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",sid,x)))}">{sl["name"]} {AR[x]["name"]}</a>' for x in pool if x!=aid)+"</p>"
        if a["kind"]=="d":body+=f'<p><a class="pill" href="{rel(cur,P(l,("svc",sid,"tampere")))}">{sl["name"]} Tampere</a></p>'
        if aid=="tampere" and s["dist"]:body+=f'<h2>Tampere</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",sid,x)))}">{sl["name"]} {AR[x]["name"]}</a>' for x in DISTIDS)+"</p>"
    else:
        body+=f'<h2>{w["pk"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",sid,x)))}">{sl["name"]} {AR[x]["name"]}</a>' for x in TOWNIDS)+"</p>"
        body+=f'<h2>{w["svcs"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",x)))}">{SVD[x][l]["name"]}</a>' for x in SVD if x!=sid and SVD[x]["t"]==t)+"</p>"
    body+=f'<h2>{W[l]["faq"] if False else ("Usein kysyttyä" if l=="fi" else "FAQ")}</h2>{faq_html(faqs)}{form(l,cur,sid,aid if aid else "tampere")}</div>'
    ld={"@type":"Service","name":h1,"serviceType":sl["name"],"provider":{"@id":BASE+"/#org"},"areaServed":a["name"] if a else "Pirkanmaa","description":desc}
    if s["pm"]=="hourly":ld["offers"]={"@type":"Offer","priceCurrency":"EUR","price":"120","description":"2 movers + truck, per hour"}
    elif s["pm"]=="table":ld["offers"]={"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":"150","highPrice":"550"}
    elif s["pm"].startswith("size:"):
        lo,hi=[x.replace(" €","").replace(" ","") for x in SZ[s["pm"][5:]][3].split("–")];ld["offers"]={"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":lo,"highPrice":hi}
    page(l,key,title,desc,body,crumbs,extra_ld=ld,faqs=faqs)
for l in("fi","en"):
    for sid in SVD:
        svc_page(l,sid)
        for tid in TOWNIDS:svc_page(l,sid,tid)
        if SVD[sid]["dist"]:
            for did in DISTIDS:svc_page(l,sid,did)
# ---------- home, prices, areas, faq, contact, thanks
for l in("fi","en"):
    w=W[l];fi=l=="fi"
    cur=P(l,("home",));
    h1="Muutto ja siivous Tampereella" if fi else "Moving and cleaning in Tampere"
    intro="Ammattimaiset muuttomiehet ja muuttosiivous Tampereella ja koko Pirkanmaalla. Selkeä hinta, nopea aloitus ja suora yhteys tekijöihin." if fi else "Professional movers and move-out cleaning in Tampere and all of Pirkanmaa. Clear prices, fast start and a direct line to the crew."
    cards="".join(f'<a class="card l" href="{rel(cur,P(l,("svc",s)))}"><h3>{SVD[s][l]["name"]} →</h3><p>{SVD[s][l]["intro"].split(". ")[0]}.</p><div class="price">{pricetext(l,SVD[s]).split(" ",1)[1] if False else ""}</div></a>' for s in SVD)
    faqs=FQ[l]["g"]+FQ[l]["m"][:4]+FQ[l]["c"][:4]
    body=f'<section class="hero"><div class="w"><h1>{h1}</h1><p>{intro}</p><div class="row"><a class="btn" href="#form">{w["quote"]}</a><a class="btn g" href="{TELH}">☎ {TEL}</a></div></div></section><div class="w"><h2>{w["svcs"]}</h2><div class="grid">{cards}</div><h2>{w["pr"]}</h2>{price_block(l,cur,SVD["moving"])}<h3 style="margin-top:20px">{SVD["cleaning"][l]["name"]}</h3>{table(l)}<h2>{w["why"]}</h2>{ul(SVD["moving"][l]["pts"]+SVD["cleaning"][l]["pts"])}<h2>{w["pk"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc","moving",t)))}">{w["mv"]} {AR[t]["name"]}</a><a class="pill" href="{rel(cur,P(l,("svc","cleaning",t)))}">{w["cl"]} {AR[t]["name"]}</a>' for t in TOWNIDS)+f'</p><h2>{"Usein kysyttyä" if fi else "FAQ"}</h2>{faq_html(faqs)}{form(l,cur,"moving","tampere")}</div>'
    page(l,("home",),h1+" | Palvelu Tampere",(intro+" "+w["call"]+" "+TEL)[:300],body,[],faqs=faqs)
    # prices
    cur=P(l,("prices",));ttl="Hinnasto – muutto ja muuttosiivous" if fi else "Prices – moving and move-out cleaning"
    body=f'<div class="w"><h1 style="margin-top:28px">{ttl}</h1><h2>{SVD["moving"][l]["name"]}</h2>{price_block(l,cur,SVD["moving"])}<h2>{SVD["cleaning"][l]["name"]}</h2>{table(l)}{form(l,cur,"moving","tampere")}</div>'
    page(l,("prices",),ttl+" | Palvelu Tampere",("Muuttomiehet + auto 120 €/h, 3 miestä 150 €/h. Muuttosiivous 150–550 € asunnon koon mukaan." if fi else "Movers + truck €120/h, 3 movers €150/h. Move-out cleaning €150–550 by home size."),body,[home_crumb(l),(w["pr"],cur)])
    # areas
    cur=P(l,("areas",));ttl="Palvelualueet – Tampere ja Pirkanmaa" if fi else "Service areas – Tampere and Pirkanmaa"
    body=f'<div class="w"><h1 style="margin-top:28px">{ttl}</h1>'
    for t in TOWNIDS:
        body+=f'<h2>{AR[t]["name"]}</h2><p>'+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",s,t)))}">{SVD[s][l]["name"]} {AR[t]["name"]}</a>' for s in SVD)+"</p>"
        if t=="tampere":body+="<p>"+"".join(f'<a class="pill" href="{rel(cur,P(l,("svc",s,d)))}">{SVD[s][l]["name"]} {AR[d]["name"]}</a>' for s in ("moving","cleaning") for d in DISTIDS)+"</p>"
    body+=form(l,cur,"moving","tampere")+"</div>"
    page(l,("areas",),ttl+" | Palvelu Tampere",("Muutto ja muuttosiivous Tampereella, Nokialla, Pirkkalassa, Kangasalla, Lempäälässä, Ylöjärvellä, Orivedellä, Valkeakoskella ja lähialueilla." if fi else "Moving and move-out cleaning in Tampere, Nokia, Pirkkala, Kangasala, Lempäälä, Ylöjärvi, Orivesi, Valkeakoski and nearby areas."),body,[home_crumb(l),(w["pk"],cur)])
    # faq
    cur=P(l,("faq",));ttl="Usein kysyttyä – muutto ja muuttosiivous" if fi else "FAQ – moving and move-out cleaning"
    allq=FQ[l]["g"]+FQ[l]["m"]+FQ[l]["c"]
    body=f'<div class="w"><h1 style="margin-top:28px">{ttl}</h1><h2>{SVD["moving"][l]["name"]}</h2>{faq_html(FQ[l]["m"])}<h2>{SVD["cleaning"][l]["name"]}</h2>{faq_html(FQ[l]["c"])}<h2>Palvelu Tampere</h2>{faq_html(FQ[l]["g"])}{form(l,cur,"moving","tampere")}</div>'
    page(l,("faq",),ttl+" | Palvelu Tampere",("Vastauksia muuton ja muuttosiivouksen hintoihin, kestoon ja sisältöön Tampereella." if fi else "Answers about moving and move-out cleaning prices, duration and scope in Tampere."),body,[home_crumb(l),(w["faq"],cur)],faqs=allq)
    # contact
    cur=P(l,("contact",));ttl="Yhteystiedot ja tarjouspyyntö" if fi else "Contact and quote request"
    body=f'<div class="w"><h1 style="margin-top:28px">{ttl}</h1><p>☎ <a href="{TELH}">{TEL}</a><br>✉ <a href="mailto:{MAIL}">{MAIL}</a><br>Y-tunnus 3549202-5</p>{form(l,cur,"moving","tampere")}</div>'
    page(l,("contact",),ttl+" | Palvelu Tampere",(f"Soita {TEL} tai pyydä tarjous muutosta ja muuttosiivouksesta." if fi else f"Call {TEL} or request a quote for moving and move-out cleaning."),body,[home_crumb(l),(w["ct"],cur)])
    # thanks
    cur=P(l,("thanks",))
    body=f'<div class="w"><h1 style="margin-top:40px">{"Kiitos!" if fi else "Thank you!"}</h1><p>{"Olemme saaneet tarjouspyyntösi ja otamme yhteyttä pian." if fi else "We received your request and will be in touch shortly."}</p><p><a class="btn" href="{rel(cur,P(l,("home",)))}">{w["home"]}</a></p></div>'
    page(l,("thanks",),("Kiitos | Palvelu Tampere" if fi else "Thank you | Palvelu Tampere"),"-",body,[],noindex=True)
# ---------- 404, sitemap, robots, assets
os.makedirs(OUT+"/assets",exist_ok=True);shutil.copy("/tmp/w/style.css",OUT+"/assets/style.css")
l="fi";cur="404.html"
html404=f'''<!DOCTYPE html><html lang="fi"><head><meta charset="utf-8">{TRACK}<title>404 | Palvelu Tampere</title><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="stylesheet" href="{BASE}/assets/style.css"></head><body><div class="w" style="padding:60px 20px"><h1>404</h1><p>Sivua ei löytynyt / Page not found.</p><p><a class="btn" href="{BASE}/">Palvelu Tampere</a> <a class="btn g" href="{BASE}/en/">English</a></p></div></body></html>'''
open(OUT+"/404.html","w",encoding="utf-8").write(html404)
open(OUT+"/.nojekyll","w").write("")
open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
x=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
seen=set()
for key in PAGES:
    if key[0]=="thanks" or key in seen:continue
    seen.add(key)
    pr="1.0" if key[0]=="home" else "0.9" if (key[0]=="svc" and len(key)==2) else "0.7" if key[0]=="svc" else "0.6"
    for l in("fi","en"):
        x.append(f'<url><loc>{BASE}/{P(l,key)}</loc><lastmod>{LAST}</lastmod><priority>{pr}</priority><xhtml:link rel="alternate" hreflang="fi" href="{BASE}/{P("fi",key)}"/><xhtml:link rel="alternate" hreflang="en" href="{BASE}/{P("en",key)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/{P("fi",key)}"/></url>')
x.append("</urlset>");open(OUT+"/sitemap.xml","w").write("\n".join(x))
print(len(seen)*2,"indexable pages in sitemap")

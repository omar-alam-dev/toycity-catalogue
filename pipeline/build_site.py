# -*- coding: utf-8 -*-
"""Toy City — the whole site, in the approved city-plan direction.

Writes everything into toycity_v2/site/. The existing 173-product build in
toycity_pub/ is never read for anything but its photograph files and is never
written to.

Pages, per language:
  index.html          the plan
  toys.html           the whole catalogue, with search, filters and sort
  d-<district>.html   eight districts
  ages.html           the age ruler as an index
  age-<band>.html     six age bands
  gift.html           the three-question finder, over the real catalogue
  saved.html          what the visitor kept, from their own browser
  ordering.html       how an order is actually placed
  p-<id>.html         173 products

Arabic pages carry the same names with an ar- prefix.
"""
import json, io, os, re, shutil, html, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalogue as C
import assets

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "site")
IMG = os.path.join(OUT, "img")
VERIFY = os.path.join(ROOT, "toycity_data", "wakilni_verified.json")

E = html.escape
LOCS = ("en", "ar")


def u(name, loc):
    return ("ar-" + name) if loc == "ar" else name


def page(pid):
    """A product's filename. Four of the imported ids run long enough that the
    Arabic copy of the file breaks Windows' path limit, so anything over 60
    characters is cut and given a short digest of the full id to keep it
    unique and stable between builds."""
    if len(pid) <= 48:
        return "p-%s.html" % pid
    import hashlib
    return "p-%s-%s.html" % (pid[:40].rstrip("-"),
                             hashlib.md5(pid.encode("utf-8")).hexdigest()[:6])


def num(n, loc):
    return C.arabic_digits(str(n)) if loc == "ar" else str(n)


# ── copy ────────────────────────────────────────────────────────────────────
T = {
    "en": dict(
        skip="Skip to content",
        navall="All toys", navage="By age", navgift="Find a gift", navsaved="Saved",
        menu="Menu", searchph="Search the catalogue", searchgo="Search",
        tolang="العربية", thislang="EN", switch="Switch to Arabic",
        home="Home",
        savedn="toys kept", keepon="Keep this toy", keepoff="Remove from kept",
        # home
        htitle="Toy City — a city of toys in Lebanon",
        hdesc="%s toys from Toy City, sorted into districts you can walk "
              "through. Delivery all over Lebanon.",
        heroh="A city of toys,<br>laid out as a plan",
        herop="%s toys in %s districts. Walk the plan, or tell us who it is for.",
        herocta="Open the directory", herocta2="Find a gift",
        dirk="The directory", dirh="Eight districts",
        dirp="Each district keeps one colour for the whole of this site. Once "
             "you know the colour you can stop reading the label.",
        ageh="How old is the child?",
        agep="A manufacturer stated an age for %s of the %s toys. The ruler "
             "counts only those.",
        agetally="The bars come to %s rather than %s because one toy's stated "
                 "range, %s, covers more than one band and is counted in each "
                 "band it covers. Every other toy appears once.",
        agenote="Most of these toys are labelled as a minimum age and nothing "
                "more. Where the manufacturer gave no upper age, this site "
                "does not invent one, so a toy marked 3+ sits in 3–4 years "
                "and not above it. A toy with no stated age at all is not "
                "hidden: it keeps its district, carries no age, and the shop "
                "can advise.",
        agemore="Open the age index",
        featall="See the whole district",
        featp="The largest district, %s toys. Bricks, magnetic tiles, marble "
              "runs and the kits that take an afternoon.",
        gifth="Buying for someone else?",
        giftp="Three questions, and every answer narrows the real catalogue. "
              "Nothing is recommended that the shop does not have.",
        giftcta="Start",
        # catalogue
        alltitle="All toys — Toy City",
        alldesc="Every one of the %s toys Toy City lists, with search, district, "
                "age and price filters.",
        allh="The whole catalogue",
        allp="Every toy Toy City lists. Filter it down, or search by name, "
             "brand or what it is.",
        fdist="District", fage="Age", fbrand="Brand", fprice="Price", foffer="Offer",
        filters="Filters",
        agenone="No age stated", onsale="Reduced",
        showing="Showing", of="of", toysw="toys",
        sortby="Sort", sortdef="As listed", sortaz="Name A–Z",
        sortlow="Price, low first", sorthigh="Price, high first",
        clear="Clear all",
        emptyh="Nothing matches that",
        emptyp="No toy in the catalogue answers all of those at once. Clear a "
               "filter and try again, or ask the shop.",
        # district
        dtitle="%s — Toy City",
        ddesc="%s toys in Toy City's %s district.",
        dcount="%s toys",
        # ages
        agestitle="By age — Toy City",
        agesdesc="Toy City's toys grouped by the age the manufacturer actually "
                 "stated.",
        agesh="By age",
        agesp="A toy appears here only where a manufacturer stated an age. A "
              "stated minimum puts it in the band that minimum falls in and "
              "no higher; a stated range puts it in every band the range "
              "covers.",
        bandtitle="%s — Toy City",
        banddesc="Toys Toy City lists for %s.",
        bandempty="No toy in this catalogue carries a stated age that begins "
                  "here. That is not a gap in the shop, it is a gap in what "
                  "the manufacturers printed.",
        noage="See the %s toys with no stated age",
        nophoto="Toy City has not published a photograph of this one.",
        keepshort="Keep",
        bandnote="Each of these toys is labelled from an age. Where no upper "
                 "age was given, the toy stays in the band its minimum falls "
                 "in, because nobody has said it suits an older child.",
        # gift
        gtitle="Find a gift — Toy City",
        gdesc="Three questions, answered against Toy City's real catalogue.",
        gh="Find a gift",
        gp="Answer what you know and leave the rest. Every result below is a "
           "toy Toy City actually lists. Nothing here asks for a child's "
           "name, birthday or photograph.",
        gq1="Who is it for?",
        gq1p="Pick an age band. These are the bands manufacturers stated, not "
             "guesses.",
        gq2="What do they like?",
        gq2p="One or more districts.",
        gq3="What are you spending?",
        gq3p="In US dollars, as the shop lists them.",
        gnone="Nothing chosen, so this is the whole catalogue.",
        gdropped="had to set aside: %s",
        gnbudget="budget", gndist="interest", gnage="age",
        gouth="What the shop has",
        gempty="Nothing matches that",
        gemptyp="No toy answers all of those at once. Change an answer, or ask "
                "the shop.",
        # saved
        stitle="Kept toys — Toy City",
        sdesc="The toys you kept, stored in your own browser.",
        sh="Toys you kept",
        sp="Kept in this browser only. Nothing is sent anywhere, and clearing "
           "your browser data clears this list.",
        semptyh="Nothing kept yet",
        semptyp="The star on any toy keeps it here, so you can gather a few "
                "and send the list to whoever is paying.",
        sbrowse="Open the catalogue",
        # product
        pdesc="%s from Toy City. %s",
        fbrandl="Brand", fdistl="District", fagel="Age", fpieces="Pieces",
        fdims="Dimensions", fchar="Character", fsku="Shop code",
        agerange="%s, the manufacturer's stated range.",
        agemin="%s. The manufacturer gives no upper age, so this site does not "
               "place it in an older age group.",
        agemissing="The manufacturer does not state an age for this toy, so "
                   "none is shown. The shop can advise.",
        about="About this toy",
        arfallback="",
        buy="Order on Wakilni", buyshop="Open Toy City on Wakilni",
        ask="Ask on Instagram",
        buyflag="This toy's own page in Toy City's Wakilni shop could not be "
                "confirmed, so this button opens the shop's front page "
                "instead. The exact link needs the owner's confirmation.",
        more="More in %s", seeall="See the whole district",
        corrected="The quantity printed on this listing does not agree with "
                  "itself, so no quantity is shown here until the shop "
                  "confirms it.",
        # ordering
        otitle="How ordering works — Toy City",
        odesc="Toy City sells through its own Wakilni shop. This page explains "
              "the handoff.",
        oh="How ordering works",
        op="This site is a catalogue. It does not take payment and does not "
           "hold a basket.",
        o1h="Where the order is placed",
        o1p="Every toy here links to the same toy in Toy City's own shop on "
            "Wakilni, which is where the order, the payment and the delivery "
            "are handled. %s of the %s links were opened and checked against "
            "the product name on the page.",
        o2h="Delivery",
        o2p="Toy City's own listing says delivery all over Lebanon with "
            "Wakilni. Any cost, time or minimum is Wakilni's and the shop's "
            "to state, not this site's.",
        o3h="Asking first",
        o3p="For anything the listings do not answer, including an age the "
            "manufacturer never printed, Toy City answers on Instagram.",
        # footer
        closeh="Getting it home",
        deliver="Delivery all over Lebanon with Wakilni.",
        order="Every toy on this site links to the same toy in Toy City's own "
              "Wakilni shop, which is where an order is actually placed. You "
              "can also ask on Instagram.",
        shoplabel="Open Toy City on Wakilni",
        iglabel="Message Toy City on Instagram",
        coldist="Districts", colage="By age", colsite="This site",
        howorder="How ordering works",
        disclaimer="An independent concept by Omar Alam, built from Toy City's "
                   "own public product photographs and listings. Not their "
                   "official site. Toy City has not commissioned or approved "
                   "it.",
    ),
    "ar": dict(
        skip="انتقل إلى المحتوى",
        navall="كل الألعاب", navage="حسب العمر", navgift="ابحث عن هدية",
        navsaved="المحفوظات",
        menu="القائمة", searchph="ابحث في الكتالوغ", searchgo="ابحث",
        tolang="English", thislang="العربية", switch="Switch to English",
        home="الصفحة الأولى",
        savedn="لعبة محفوظة", keepon="احفظ هذه اللعبة", keepoff="أزِل من المحفوظات",
        htitle="توي سيتي — مدينة ألعاب في لبنان",
        hdesc="%s لعبة من توي سيتي، مرتّبة في أحياء يمكنك التجوّل فيها. توصيل "
              "إلى كل لبنان.",
        heroh="مدينة ألعاب،<br>مرسومة كمخطّط",
        herop="%s لعبة في %s أحياء. تجوّل في المخطّط، أو قل لنا لمن الهدية.",
        herocta="افتح الدليل", herocta2="ابحث عن هدية",
        dirk="الدليل", dirh="ثمانية أحياء",
        dirp="لكل حي لون واحد في هذا الموقع كلّه. متى عرفت اللون، لم تعد بحاجة "
             "إلى قراءة الاسم.",
        ageh="كم عمر الطفل؟",
        agep="الشركة المصنّعة ذكرت عمرًا لـ %s لعبة من أصل %s. المسطرة تَعُدّ "
             "هذه وحدها.",
        agetally="مجموع الأعمدة %s لا %s، لأن لعبة واحدة عمرها المذكور "
                 "%s يمتدّ على أكثر من نطاق، فتُحسب في كل نطاق يغطّيه. "
                 "وكل لعبة أخرى تظهر مرة واحدة.",
        agenote="معظم هذه الألعاب تحمل عمرًا أدنى ولا شيء أكثر. وحيث لم تذكر "
                "الشركة عمرًا أقصى، لا يختلق هذا الموقع واحدًا، فاللعبة "
                "المكتوب عليها ٣ سنوات فأكثر تبقى في نطاق من ٣ إلى ٤ سنوات "
                "ولا تصعد فوقه. "
                "واللعبة التي لم يُذكر لها عمر أصلًا ليست مخفيّة: تبقى في "
                "حيّها، بلا عمر عليها، ويمكن للمحل أن يفيدك.",
        agemore="افتح فهرس الأعمار",
        featall="شاهد الحي كاملًا",
        featp="أكبر حي، %s لعبة. مكعّبات وبلاط مغناطيسي ومسارات كرات وأطقم "
              "تأخذ بعد الظهر كلّه.",
        gifth="تشتري لشخص آخر؟",
        giftp="ثلاثة أسئلة، وكل إجابة تضيّق الكتالوغ الحقيقي. لا يُقترح شيء "
              "ليس موجودًا في المحل.",
        giftcta="ابدأ",
        alltitle="كل الألعاب — توي سيتي",
        alldesc="كل الألعاب الـ%s التي يعرضها توي سيتي، مع البحث والتصفية "
                "بالحي والعمر والسعر.",
        allh="الكتالوغ كاملًا",
        allp="كل لعبة يعرضها توي سيتي. ضيّق النتائج، أو ابحث بالاسم أو "
             "الماركة أو نوع اللعبة.",
        fdist="الحي", fage="العمر", fbrand="الماركة", fprice="السعر",
        foffer="العروض", filters="التصفية",
        agenone="بلا عمر مذكور", onsale="مخفّضة",
        showing="تظهر", of="من", toysw="لعبة",
        sortby="الترتيب", sortdef="كما هي معروضة", sortaz="الاسم أ–ي",
        sortlow="الأرخص أولًا", sorthigh="الأغلى أولًا",
        clear="امسح الكل",
        emptyh="لا شيء يطابق ذلك",
        emptyp="لا لعبة في الكتالوغ تستجيب لكل هذه الشروط معًا. امسح شرطًا "
               "وأعد المحاولة، أو اسأل المحل.",
        dtitle="%s — توي سيتي",
        ddesc="%s لعبة في حي %s من توي سيتي.",
        dcount="%s لعبة",
        agestitle="حسب العمر — توي سيتي",
        agesdesc="ألعاب توي سيتي مجموعة حسب العمر الذي ذكرته الشركة فعلًا.",
        agesh="حسب العمر",
        agesp="لا تظهر لعبة هنا إلا إذا ذكرت الشركة المصنّعة عمرًا. والعمر "
              "الأدنى يضعها في النطاق الذي يقع فيه هذا الحدّ ولا يرفعها فوقه، "
              "أما العمر الممتدّ فيضعها في كل نطاق يغطّيه.",
        bandtitle="%s — توي سيتي",
        banddesc="ألعاب يعرضها توي سيتي لعمر %s.",
        bandempty="لا لعبة في هذا الكتالوغ تحمل عمرًا مذكورًا يبدأ هنا. وهذا "
                  "ليس نقصًا في المحل، بل في ما طبعته الشركات المصنّعة.",
        noage="شاهد الـ%s لعبة التي لا عمر مذكورًا لها",
        nophoto="لم ينشر توي سيتي صورة لهذه اللعبة.",
        keepshort="احفظ",
        bandnote="كل لعبة من هذه مكتوب عليها عمر أدنى. وحيث لم يُذكر عمر أقصى، "
                 "تبقى اللعبة في نطاق عمرها الأدنى، لأن أحدًا لم يقل إنها "
                 "تناسب طفلًا أكبر.",
        gtitle="ابحث عن هدية — توي سيتي",
        gdesc="ثلاثة أسئلة، تُجاب من كتالوغ توي سيتي الحقيقي.",
        gh="ابحث عن هدية",
        gp="أجب عمّا تعرفه واترك الباقي. كل نتيجة أدناه لعبة يعرضها توي سيتي "
           "فعلًا. ولا شيء هنا يسأل عن اسم طفل أو تاريخ ميلاده أو صورته.",
        gq1="لمن الهدية؟",
        gq1p="اختر نطاق عمر. هذه النطاقات هي ما ذكرته الشركات المصنّعة، لا "
             "تخمينات.",
        gq2="ماذا يحب؟",
        gq2p="حي واحد أو أكثر.",
        gq3="كم تريد أن تنفق؟",
        gq3p="بالدولار الأميركي، كما يعرضها المحل.",
        gnone="لم تختر شيئًا، فهذا هو الكتالوغ كاملًا.",
        gdropped="تعذّر الالتزام بـ: %s",
        gnbudget="السعر", gndist="الاهتمام", gnage="العمر",
        gouth="ما يوجد في المحل",
        gempty="لا شيء يطابق ذلك",
        gemptyp="لا لعبة تستجيب لكل هذه الشروط معًا. غيّر إجابة، أو اسأل المحل.",
        stitle="المحفوظات — توي سيتي",
        sdesc="الألعاب التي حفظتها، مخزّنة في متصفّحك وحده.",
        sh="ألعاب حفظتها",
        sp="محفوظة في هذا المتصفّح وحده. لا يُرسل شيء إلى أي مكان، ومسح بيانات "
           "المتصفّح يمسح هذه القائمة.",
        semptyh="لم تحفظ شيئًا بعد",
        semptyp="النجمة على أي لعبة تحفظها هنا، فتجمع عددًا منها وترسل القائمة "
                "إلى من سيدفع.",
        sbrowse="افتح الكتالوغ",
        pdesc="%s من توي سيتي. %s",
        fbrandl="الماركة", fdistl="الحي", fagel="العمر", fpieces="عدد القطع",
        fdims="الأبعاد", fchar="الشخصية", fsku="رمز المحل",
        agerange="%s، وهو النطاق الذي ذكرته الشركة المصنّعة.",
        agemin="%s. الشركة المصنّعة لا تذكر عمرًا أقصى، فلا يضعها هذا الموقع في "
               "نطاق عمري أكبر.",
        agemissing="الشركة المصنّعة لا تذكر عمرًا لهذه اللعبة، فلا يُعرض عمر. "
                   "ويمكن للمحل أن يفيدك.",
        about="عن هذه اللعبة",
        arfallback="هذا الوصف بالإنكليزية كما كتبته الشركة المصنّعة. لم تُترجم "
                   "هذه اللعبة بعد.",
        buy="اطلبها من وكيلني", buyshop="افتح توي سيتي على وكيلني",
        ask="اسأل على إنستغرام",
        buyflag="تعذّر التأكد من صفحة هذه اللعبة في متجر توي سيتي على وكيلني، "
                "فيفتح هذا الزر صفحة المتجر الرئيسية. الرابط الدقيق يحتاج "
                "تأكيد صاحب المحل.",
        more="المزيد في %s", seeall="شاهد الحي كاملًا",
        corrected="العدد المطبوع على هذا الإعلان لا يتفق مع نفسه، فلا يُعرض "
                  "هنا أي عدد إلى أن يؤكّده المحل.",
        otitle="كيف يتم الطلب — توي سيتي",
        odesc="توي سيتي يبيع عبر متجره على وكيلني. هذه الصفحة تشرح الانتقال.",
        oh="كيف يتم الطلب",
        op="هذا الموقع كتالوغ. لا يستوفي دفعًا ولا يحتفظ بسلّة شراء.",
        o1h="أين يُنفَّذ الطلب",
        o1p="كل لعبة هنا ترتبط باللعبة نفسها في متجر توي سيتي على وكيلني، "
            "وهناك يُنفَّذ الطلب والدفع والتوصيل. وقد فُتح %s رابطًا من أصل "
            "%s وقُوبل باسم المنتج على الصفحة.",
        o2h="التوصيل",
        o2p="إعلان توي سيتي نفسه يقول: توصيل إلى كل لبنان مع وكيلني. وأي كلفة "
            "أو مدة أو حد أدنى يذكرها وكيلني والمحل، لا هذا الموقع.",
        o3h="السؤال أولًا",
        o3p="لكل ما لا تجيب عنه الإعلانات، ومن ذلك عمر لم تطبعه الشركة "
            "المصنّعة، يجيب توي سيتي على إنستغرام.",
        closeh="كيف تصل إليك",
        deliver="توصيل إلى كل لبنان مع وكيلني.",
        order="كل لعبة في هذا الموقع ترتبط باللعبة نفسها في متجر توي سيتي على "
              "وكيلني، وهناك يُنفَّذ الطلب فعلًا. ويمكنك أيضًا السؤال عبر "
              "إنستغرام.",
        shoplabel="افتح توي سيتي على وكيلني",
        iglabel="راسل توي سيتي على إنستغرام",
        coldist="الأحياء", colage="حسب العمر", colsite="هذا الموقع",
        howorder="كيف يتم الطلب",
        disclaimer="مشروع مستقل من إعداد عمر علم، مبني على صور ومعلومات توي "
                   "سيتي المنشورة. ليس موقعهم الرسمي، ولم يكلّفوا به ولم "
                   "يوافقوا عليه.",
    ),
}

IG = "https://ig.me/m/toycity.lb"

FONTS = {
    "en": ('<link rel="preconnect" href="https://fonts.googleapis.com">'
           '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
           'family=Archivo:wdth,wght@62..125,400..800&display=swap">'),
    "ar": ('<link rel="preconnect" href="https://fonts.googleapis.com">'
           '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
           'family=Archivo:wdth,wght@62..125,400..800&'
           'family=Cairo:wght@400;600;800&display=swap">'),
}


# ── chrome ──────────────────────────────────────────────────────────────────
def head(loc, title, desc, here, img="", bodyattr=""):
    t = T[loc]
    css = '<link rel="stylesheet" href="site.css">'
    if loc == "ar":
        css += '<link rel="stylesheet" href="rtl.css">'
    alt = u(here, "ar" if loc == "en" else "en")
    return """<!doctype html>
<html lang="%s" dir="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#0E3257">
<meta property="og:type" content="website">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<link rel="alternate" hreflang="%s" href="%s">
%s
%s
</head>
<body%s>
<a class="skip" href="#main">%s</a>
""" % (loc, "rtl" if loc == "ar" else "ltr", E(title), E(desc), E(title), E(desc),
       "ar" if loc == "en" else "en", E(alt), FONTS[loc], css, bodyattr,
       E(t["skip"]))


def navlinks(loc, cur):
    t = T[loc]
    items = [("toys", t["navall"], u("toys.html", loc)),
             ("ages", t["navage"], u("ages.html", loc)),
             ("gift", t["navgift"], u("gift.html", loc)),
             ("saved", t["navsaved"], u("saved.html", loc))]
    out = []
    for key, label, href in items:
        badge = ('<span class="count" data-saved-count hidden></span>'
                 if key == "saved" else "")
        cu = ' aria-current="page"' if key == cur else ""
        out.append('<a href="%s"%s>%s%s</a>' % (E(href), cu, E(label), badge))
    return "\n      ".join(out)


def searchform(loc, extra=""):
    t = T[loc]
    return ("""<form class="find%s" role="search" action="%s" method="get">
      <span aria-hidden="true">&#9906;</span>
      <input type="search" name="q" placeholder="%s" aria-label="%s">
      <button type="submit" aria-label="%s" aria-hidden="false">&rarr;</button>
    </form>""" % (extra, E(u("toys.html", loc)), E(t["searchph"]),
                  E(t["searchph"]), E(t["searchgo"])))


def langtoggle(loc, here):
    t = T[loc]
    other = "ar" if loc == "en" else "en"
    return ('<a class="lang" href="%s" hreflang="%s" aria-label="%s">'
            '<span class="%s" lang="en">EN</span>'
            '<span class="sep" aria-hidden="true">|</span>'
            '<span class="%s" lang="ar">العربية</span></a>'
            % (E(u(here, other)), other, E(t["switch"]),
               "on" if loc == "en" else "off",
               "on" if loc == "ar" else "off"))


def bar(loc, here, cur=""):
    t = T[loc]
    return """
<header class="bar">
  <div class="wrap">
    <a class="logo" href="%s"><img src="img/_logo.png" alt="" width="34" height="34"><b>%s</b></a>
    <nav aria-label="%s">
      %s
    </nav>
    %s
    %s
    <button class="burger" type="button" data-burger aria-expanded="false"
            aria-controls="menu">%s</button>
  </div>
  <div class="wrap sheet" id="menu" data-sheet hidden>
    %s
    <nav aria-label="%s">
      %s
    </nav>
    %s
  </div>
</header>
""" % (E(u("index.html", loc)), E("Toy City" if loc == "en" else "توي سيتي"),
       E(t["navall"]), navlinks(loc, cur), langtoggle(loc, here),
       searchform(loc), E(t["menu"]), searchform(loc), E(t["navall"]),
       navlinks(loc, cur), langtoggle(loc, here))


def footer(loc, shop, cats, bandcounts):
    t = T[loc]
    dl = "".join('<a href="%s">%s</a>' % (E(u("d-%s.html" % C.slug(c), loc)),
                                          E(dname(c, loc)))
                 for c, _n in cats)
    al = "".join('<a href="%s">%s</a>' % (E(u("age-%s.html" % sl, loc)),
                                          E(bname(sl, loc)))
                 for sl, _en, _ar, _lo, _hi in C.BANDS)
    sl = "".join('<a href="%s">%s</a>' % (E(u(h, loc)), E(lb)) for h, lb in
                 (("toys.html", t["navall"]), ("gift.html", t["navgift"]),
                  ("saved.html", t["navsaved"]), ("ordering.html", t["howorder"])))
    return """
<footer class="close">
  <div class="wrap">
    <h2 class="sign">%s</h2>
    <p>%s %s</p>
    <div class="links">
      <a class="go" href="%s" rel="noopener">%s</a>
      <a href="%s" rel="noopener">%s</a>
    </div>
    <div class="cols">
      <div><h3>%s</h3>%s</div>
      <div><h3>%s</h3>%s</div>
      <div><h3>%s</h3>%s</div>
    </div>
    <p class="small">%s</p>
  </div>
</footer>
<script src="app.js" defer></script>
</body>
</html>
""" % (E(t["closeh"]), E(t["deliver"]), E(t["order"]),
       E(shop["marketplace"]), E(t["shoplabel"]), E(IG), E(t["iglabel"]),
       E(t["coldist"]), dl, E(t["colage"]), al, E(t["colsite"]), sl,
       E(t["disclaimer"]))


def dname(cat, loc):
    return C.AR_DISTRICT.get(cat, cat) if loc == "ar" else cat


def bname(sl, loc):
    for s, en, ar, _lo, _hi in C.BANDS:
        if s == sl:
            return ar if loc == "ar" else en
    return sl


def pname(sl, loc):
    for s, en, ar, _lo, _hi in C.PRICE_BANDS:
        if s == sl:
            return ar if loc == "ar" else en
    return sl


def age_tally(loc, products, bands):
    """One line under the ruler, where the bars and the headline disagree.

    59 toys carry a stated age and the bars total 61. There is no error in
    that: 58 of the 59 state a minimum only and sit in one band each, while
    one states a real range that covers three bands and is counted in all
    three. Rather than leave a visitor to find the arithmetic wrong, the
    page says so. The sentence is written only in the case it describes,
    one toy spanning several bands, so it cannot become untrue quietly.
    """
    stated = sum(1 for p in products if p["age_kind"] != "none")
    total = sum(bands.values())
    spans = [p for p in products if len(p["bands"]) > 1]
    if total == stated or len(spans) != 1:
        return ""
    label = spans[0]["age_ar"] if loc == "ar" else spans[0]["age_en"]
    return ('      <p class="note tally">%s</p>\n'
            % E(T[loc]["agetally"] % (num(total, loc), num(stated, loc), label)))


# ── a product card ──────────────────────────────────────────────────────────
def card(p, loc, keep=True):
    t = T[loc]
    # The card prints the brand on its own line, so the title drops a leading
    # copy of it. data-text below keeps both full names, so a search for the
    # brand still finds the toy.
    name = p["short_ar"] if loc == "ar" else p["short"]
    pay = p.get("sale_price") or p["price"]
    price = C.money(pay, loc)
    was = C.money(p["price"], loc) if p.get("sale_price") else ""
    age = p["age_ar"] if loc == "ar" else p["age_en"]
    text = " ".join([p["name"], p["name_ar"], p.get("brand") or "",
                     p["category"], dname(p["category"], loc)]
                    + list(p.get("tags") or [])).lower()
    bits = []
    if p["img"]:
        bits.append('<span class="shot"><img src="img/%s" alt="%s" '
                    'loading="lazy" decoding="async"></span>'
                    % (E(p["img"]), E(name)))
    else:
        bits.append('<span class="shot"></span>')
    bits.append('<span class="meta">')
    if p.get("brand"):
        bits.append('<span class="brand">%s</span>' % E(p["brand"]))
    bits.append("<h3>%s</h3>" % E(name))
    line = []
    if price:
        line.append('<span class="price">%s</span>' % E(price))
    if was:
        line.append('<span class="was">%s</span>' % E(was))
    if age:
        line.append('<span class="age">%s</span>' % E(age))
    bits.append('<span class="line">%s</span></span>' % "".join(line))
    keepbtn = ""
    if keep:
        keepbtn = ('<button class="keep" type="button" data-keep="%s" '
                   'data-on="%s" data-off="%s" aria-pressed="false">&#9734;</button>'
                   % (E(p["id"]), E("%s: %s" % (t["keepon"], name)),
                      E("%s: %s" % (t["keepoff"], name))))
    return ("""      <article class="card" data-card data-id="%s" data-dist="%s" """
            """data-bands="%s" data-brand="%s" data-pband="%s" data-sale="%s" """
            """data-pay="%s" data-sortname="%s" data-text="%s" style="--rule:%s">
%s        <a class="hit" href="%s">%s</a>
      </article>"""
            % (E(p["id"]), E(p["dslug"]),
               E(" ".join(p["bands"]) if p["bands"] else "none"),
               E(C.slug(p.get("brand") or "none")), E(p["pband"]),
               "yes" if p.get("sale_price") else "no",
               "%.2f" % float(pay), E(name.lower()), E(text), p["colour"],
               ("        " + keepbtn + "\n") if keepbtn else "",
               E(u(page(p["id"]), loc)), "".join(bits)))


# ── the filter rail ─────────────────────────────────────────────────────────
def rail(loc, products, lock=None):
    """lock is the group already fixed by the page, which is then left out."""
    t = T[loc]
    groups = []

    def chips(title, rows):
        if not rows:
            return ""
        return ('<div class="fgroup"><h2>%s</h2><div class="chips">%s</div></div>'
                % (E(title), "".join(rows)))

    if lock != "dist":
        c = {}
        for p in products:
            c[p["category"]] = c.get(p["category"], 0) + 1
        rows = []
        for cat, n in sorted(c.items(), key=lambda kv: -kv[1]):
            rows.append('<button class="f" type="button" data-group="dist" '
                        'data-value="%s" aria-pressed="false" style="--rule:%s">'
                        '<span class="dot"></span>%s<span class="n">%s</span>'
                        '</button>'
                        % (E(C.slug(cat)), C.DISTRICT.get(cat, "#44566B"),
                           E(dname(cat, loc)), E(num(n, loc))))
        groups.append(chips(t["fdist"], rows))

    if lock != "bands":
        cb = C.counts_by_band(products)
        nostated = sum(1 for p in products if not p["bands"])
        rows = []
        for sl, en, ar, _lo, _hi in C.BANDS:
            if not cb[sl]:
                continue
            rows.append('<button class="f" type="button" data-group="bands" '
                        'data-value="%s" aria-pressed="false">%s'
                        '<span class="n">%s</span></button>'
                        % (E(sl), E(ar if loc == "ar" else en),
                           E(num(cb[sl], loc))))
        if nostated:
            rows.append('<button class="f" type="button" data-group="bands" '
                        'data-value="none" aria-pressed="false">%s'
                        '<span class="n">%s</span></button>'
                        % (E(t["agenone"]), E(num(nostated, loc))))
        groups.append(chips(t["fage"], rows))

    b = {}
    for p in products:
        if p.get("brand"):
            b[p["brand"]] = b.get(p["brand"], 0) + 1
    if len(b) > 1:
        rows = []
        for br, n in sorted(b.items(), key=lambda kv: (-kv[1], kv[0])):
            rows.append('<button class="f" type="button" data-group="brand" '
                        'data-value="%s" aria-pressed="false">%s'
                        '<span class="n">%s</span></button>'
                        % (E(C.slug(br)), E(br), E(num(n, loc))))
        groups.append(chips(t["fbrand"], rows))

    pb = {}
    for p in products:
        pb[p["pband"]] = pb.get(p["pband"], 0) + 1
    rows = []
    for sl, en, ar, _lo, _hi in C.PRICE_BANDS:
        if not pb.get(sl):
            continue
        rows.append('<button class="f" type="button" data-group="pband" '
                    'data-value="%s" aria-pressed="false">%s'
                    '<span class="n">%s</span></button>'
                    % (E(sl), E(ar if loc == "ar" else en), E(num(pb[sl], loc))))
    if len(rows) > 1:
        groups.append(chips(t["fprice"], rows))

    nsale = sum(1 for p in products if p.get("sale_price"))
    if nsale:
        rows = ['<button class="f" type="button" data-group="sale" '
                'data-value="yes" aria-pressed="false">%s<span class="n">%s</span>'
                '</button>' % (E(t["onsale"]), E(num(nsale, loc)))]
        groups.append(chips(t["foffer"], rows))

    # The toggle is rendered hidden and the rail is rendered open, so that with
    # no script a phone sees exactly what it saw before: every chip, no control
    # that does nothing. The script reveals the toggle and closes the rail,
    # which only has an effect under 760px, where forty chips otherwise stand
    # between the top of the page and the first toy.
    toggle = ('<button class="rail-toggle" type="button" data-rail-toggle hidden '
              'aria-expanded="true" aria-controls="filters">%s'
              '<span class="n" data-rail-n hidden></span></button>'
              % E(t["filters"]))
    return ('<form class="rail" id="filters" data-filters onsubmit="return false">'
            '%s%s</form>' % (toggle, "".join(groups)))


def results_head(loc, n, total):
    t = T[loc]
    return """      <div class="rhead">
        <p class="rcount">%s <span data-n>%s</span> %s %s %s</p>
        <div class="tools">
          <label class="inpage">
            <span aria-hidden="true">&#9906;</span>
            <input type="search" data-q placeholder="%s" aria-label="%s">
          </label>
          <label>%s
            <select data-sort>
              <option value="default">%s</option>
              <option value="az">%s</option>
              <option value="low">%s</option>
              <option value="high">%s</option>
            </select>
          </label>
          <button class="btn small" type="button" data-clear hidden>%s</button>
        </div>
      </div>""" % (E(t["showing"]), E(num(n, loc)), E(t["of"]),
                   E(num(total, loc)), E(t["toysw"]),
                   E(t["searchph"]), E(t["searchph"]), E(t["sortby"]),
                   E(t["sortdef"]), E(t["sortaz"]), E(t["sortlow"]),
                   E(t["sorthigh"]), E(t["clear"]))


def empty(loc, h, p):
    return ('      <div class="empty" data-empty hidden>\n'
            '        <h2 class="sign">%s</h2>\n        <p>%s</p>\n'
            '      </div>' % (E(h), E(p)))


def grid(products, loc):
    return ('      <div class="grid" data-grid>\n%s\n      </div>'
            % "\n".join(card(p, loc) for p in products))


# ── the home page ───────────────────────────────────────────────────────────
# Six Brick Trick kits that build real landmarks, laid out as equal plots on a
# plan. The catalogue's own photographs are square with the toy floating in the
# middle, so equal square frames suit them instead of fighting them.
SKYLINE = ["brick-trick-tower-of-pisa", "brick-trick-tower-bridge",
           "brick-trick-pagoda", "brick-trick-santorini",
           "brick-trick-state-of-pyramids", "brick-trick-military-base"]


def home(loc, shop, products, cats, bands):
    t = T[loc]
    by_id = {p["id"]: p for p in products}
    n = len(products)

    plots = []
    for i in SKYLINE:
        p = by_id.get(i)
        if not p or not p["img"]:
            continue
        nm = p["name_ar"] if loc == "ar" else p["name"]
        short = re.sub(r"^Brick Trick ", "", nm)
        plots.append(
            '          <a class="plot" href="%s">\n'
            '            <span class="pshot"><img src="img/%s" alt="%s" '
            'decoding="async"></span>\n'
            '            <span class="pname">%s</span>\n'
            '            <span class="pprice">%s</span>\n'
            '          </a>\n'
            % (E(u(page(p["id"]), loc)), E(p["img"]), E(nm), E(short),
               E(C.money(p.get("sale_price") or p["price"], loc))))

    biggest = cats[0][1]
    rows = []
    for cat, c in cats:
        shot = ""
        for p in products:
            if p["category"] == cat and p["img"] and p["cutout"]:
                shot = ('<img src="img/%s" alt="" loading="lazy" '
                        'decoding="async">' % E(p["img"]))
                break
        rows.append(
            '        <a class="district" href="%s" style="--rule:%s">\n'
            '          <span class="swatch"></span>\n'
            '          <span class="dname">%s</span>\n'
            '          <span class="meter"><span style="inline-size:%.1f%%">'
            '</span></span>\n'
            '          <span class="dcount">%s</span>\n'
            '          <span class="dshot">%s</span>\n        </a>'
            % (E(u("d-%s.html" % C.slug(cat), loc)),
               C.DISTRICT.get(cat, "#44566B"), E(dname(cat, loc)),
               100.0 * c / biggest, E(num(c, loc)), shot))

    top = max(bands.values()) or 1
    ruler = []
    for sl, en, ar, _lo, _hi in C.BANDS:
        c = bands[sl]
        ruler.append(
            '          <a class="band%s" href="%s">\n'
            '            <span class="bh" style="block-size:%dpx"></span>\n'
            '            <span class="bn">%s</span>\n'
            '            <span class="bc">%s</span>\n          </a>'
            % (" vacant" if not c else "", E(u("age-%s.html" % sl, loc)),
               max(6, round(150.0 * c / top)) if c else 6,
               E(ar if loc == "ar" else en), E(num(c, loc))))

    stated = sum(1 for p in products if p["age_kind"] != "none")
    featcat = cats[0][0]
    feat = [p for p in products
            if p["category"] == featcat and p["img"] and p["cutout"]][:4]

    body = """
  <section class="plan">
    <div class="wrap">
      <div>
        <h1 class="sign">%(heroh)s</h1>
        <p class="lede">%(herop)s</p>
        <div class="cta">
          <a class="btn go" href="%(toys)s">%(herocta)s</a>
          <a class="btn quiet" href="%(gift)s">%(herocta2)s</a>
        </div>
      </div>
      <div class="block">
%(plots)s      </div>
    </div>
  </section>

  <section class="dir" id="dir">
    <div class="wrap">
      <p class="kick">%(dirk)s</p>
      <h2 class="sign">%(dirh)s</h2>
      <p class="lede">%(dirp)s</p>
      <div class="board">
%(rows)s
      </div>
    </div>
  </section>

  <section class="ages" id="ages">
    <div class="wrap">
      <h2 class="sign">%(ageh)s</h2>
      <p class="lede">%(agep)s</p>
      <div class="ruler">
%(ruler)s
      </div>
%(agetally)s      <p class="note">%(agenote)s</p>
      <div class="cta"><a class="btn quiet" href="%(ages)s">%(agemore)s</a></div>
    </div>
  </section>

  <section class="feat" style="--f:%(featrule)s">
    <div class="wrap">
      <div class="head">
        <div>
          <h2 class="sign">%(featname)s</h2>
          <p class="lede">%(featp)s</p>
        </div>
        <a class="btn quiet" href="%(feathref)s">%(featall)s</a>
      </div>
      <div class="grid">
%(feat)s
      </div>
    </div>
  </section>

  <section class="gift" id="gift">
    <div class="wrap">
      <div>
        <h2 class="sign">%(gifth)s</h2>
        <p class="lede">%(giftp)s</p>
        <div class="cta"><a class="btn go" href="%(gift)s">%(giftcta)s</a></div>
      </div>
      <div class="qs">
        <div class="q"><b>%(gq1)s</b><span>%(gq1a)s</span></div>
        <div class="q"><b>%(gq2)s</b><span>%(gq2a)s</span></div>
        <div class="q"><b>%(gq3)s</b><span>%(gq3a)s</span></div>
      </div>
    </div>
  </section>
""" % {
        "heroh": t["heroh"],
        "herop": E(t["herop"] % (num(n, loc), num(len(cats), loc))),
        "toys": E(u("toys.html", loc)), "gift": E(u("gift.html", loc)),
        "herocta": E(t["herocta"]), "herocta2": E(t["herocta2"]),
        "plots": "".join(plots),
        "dirk": E(t["dirk"]), "dirh": E(t["dirh"]), "dirp": E(t["dirp"]),
        "rows": "\n".join(rows),
        "ageh": E(t["ageh"]),
        "agep": E(t["agep"] % (num(stated, loc), num(n, loc))),
        "ruler": "\n".join(ruler), "agenote": E(t["agenote"]),
        "agetally": age_tally(loc, products, bands),
        "ages": E(u("ages.html", loc)), "agemore": E(t["agemore"]),
        "featrule": C.DISTRICT.get(featcat, "#44566B"),
        "featname": E(dname(featcat, loc)),
        "featp": E(t["featp"] % num(cats[0][1], loc)),
        "feathref": E(u("d-%s.html" % C.slug(featcat), loc)),
        "featall": E(t["featall"]),
        "feat": "\n".join(card(p, loc) for p in feat),
        "gifth": E(t["gifth"]), "giftp": E(t["giftp"]),
        "giftcta": E(t["giftcta"]),
        "gq1": E(t["gq1"]),
        "gq1a": E(" · ".join(bname(b[0], loc) for b in C.BANDS[:4])),
        "gq2": E(t["gq2"]),
        "gq2a": E(" · ".join(dname(c, loc) for c, _n in cats[:4])),
        "gq3": E(t["gq3"]),
        "gq3a": E(" · ".join(pname(b[0], loc) for b in C.PRICE_BANDS)),
    }
    return (head(loc, t["htitle"], t["hdesc"] % num(n, loc), "index.html")
            + bar(loc, "index.html")
            + '\n<main id="main">\n' + body + '\n</main>\n'
            + footer(loc, shop, cats, bands))


SHELF = """
<main id="main">
  <section class="head-band%(tint)s"%(style)s>
    <div class="wrap">
%(crumb)s      <h1 class="sign%(ruleh)s">%(h1)s</h1>
      <p class="lede">%(lede)s</p>
%(extra)s    </div>
  </section>

  <section class="shelf-sec">
    <div class="wrap shelf">
%(rail)s
      <div class="results">
%(rhead)s
%(grid)s
%(empty)s
      </div>
    </div>
  </section>
</main>
"""


def shelf_page(loc, shop, cats, bands, *, here, cur, title, desc, h1, lede,
               products, allp, rail_html, crumb="", tint="", ruleh="",
               extra="", empty_h=None, empty_p=None):
    t = T[loc]
    one = not rail_html.strip() or "fgroup" not in rail_html
    # The shelf grid is the section's own wrap; nesting .wrap and .shelf on one
    # element keeps the rail's outer edge on the same line as the headline.
    inner = SHELF % {
        "tint": tint and " tint", "style": tint and (' style="--tint:%s"' % tint),
        "crumb": crumb, "ruleh": ruleh, "h1": E(h1), "lede": E(lede),
        "extra": extra, "rail": "" if one else rail_html,
        "rhead": results_head(loc, len(products), len(products)),
        "grid": grid(products, loc),
        "empty": empty(loc, empty_h or t["emptyh"], empty_p or t["emptyp"]),
    }
    if one:
        inner = inner.replace('<div class="wrap shelf">', '<div class="wrap">')
    return (head(loc, title, desc, here)
            + bar(loc, here, cur) + inner
            + footer(loc, shop, cats, bands))


def crumbs(loc, trail):
    bits = []
    for label, href in trail:
        bits.append('<a href="%s">%s</a>' % (E(href), E(label)) if href
                    else E(label))
    return ('      <p class="crumb">%s</p>\n'
            % ' <span aria-hidden="true">/</span> '.join(bits))


def all_toys(loc, shop, products, cats, bands):
    t = T[loc]
    return shelf_page(
        loc, shop, cats, bands, here="toys.html", cur="toys",
        title=t["alltitle"], desc=t["alldesc"] % num(len(products), loc),
        h1=t["allh"], lede=t["allp"], products=products, allp=products,
        rail_html=rail(loc, products),
        crumb=crumbs(loc, [(t["home"], u("index.html", loc)), (t["navall"], "")]))


def district_page(loc, shop, products, cats, bands, cat):
    t = T[loc]
    mine = [p for p in products if p["category"] == cat]
    colour = C.DISTRICT.get(cat, "#44566B")
    return shelf_page(
        loc, shop, cats, bands, here="d-%s.html" % C.slug(cat), cur="toys",
        title=t["dtitle"] % dname(cat, loc),
        desc=t["ddesc"] % (num(len(mine), loc), dname(cat, loc)),
        h1=dname(cat, loc), lede=t["dcount"] % num(len(mine), loc),
        products=mine, allp=mine, rail_html=rail(loc, mine, lock="dist"),
        ruleh=" rule-h", tint="",
        crumb=crumbs(loc, [(t["home"], u("index.html", loc)),
                           (t["navall"], u("toys.html", loc)),
                           (dname(cat, loc), "")]),
        extra="") .replace('<h1 class="sign rule-h">',
                           '<h1 class="sign rule-h" style="--rule:%s">' % colour)


def age_page(loc, shop, products, cats, bands, sl):
    t = T[loc]
    mine = [p for p in products if sl in p["bands"]]
    label = bname(sl, loc)
    extra = ('      <p class="note">%s</p>\n' % E(t["bandnote"])) if mine else ""
    page = shelf_page(
        loc, shop, cats, bands, here="age-%s.html" % sl, cur="ages",
        title=t["bandtitle"] % label, desc=t["banddesc"] % label,
        h1=label, lede=t["dcount"] % num(len(mine), loc),
        products=mine, allp=mine, rail_html=rail(loc, mine, lock="bands"),
        crumb=crumbs(loc, [(t["home"], u("index.html", loc)),
                           (t["navage"], u("ages.html", loc)), (label, "")]),
        extra=extra,
        empty_h=None if mine else label,
        empty_p=None if mine else t["bandempty"])
    if not mine:
        # No results and no filters to clear: the designed empty state is the
        # whole of the results column.
        page = page.replace('<div class="empty" data-empty hidden>',
                            '<div class="empty" data-empty>')
    return page


def ages_index(loc, shop, products, cats, bands):
    t = T[loc]
    top = max(bands.values()) or 1
    stated = sum(1 for p in products if p["age_kind"] != "none")
    ruler = []
    for sl, en, ar, _lo, _hi in C.BANDS:
        c = bands[sl]
        ruler.append(
            '          <a class="band%s" href="%s">\n'
            '            <span class="bh" style="block-size:%dpx"></span>\n'
            '            <span class="bn">%s</span>\n'
            '            <span class="bc">%s</span>\n          </a>'
            % (" vacant" if not c else "", E(u("age-%s.html" % sl, loc)),
               max(6, round(190.0 * c / top)) if c else 6,
               E(ar if loc == "ar" else en), E(num(c, loc))))
    nostated = len(products) - stated
    body = """
<main id="main">
  <section class="head-band">
    <div class="wrap">
%(crumb)s      <h1 class="sign">%(h1)s</h1>
      <p class="lede">%(lede)s</p>
    </div>
  </section>
  <section class="ages">
    <div class="wrap">
      <div class="ruler">
%(ruler)s
      </div>
%(tally)s      <p class="note">%(note)s</p>
      <div class="cta">
        <a class="btn quiet" href="%(toysh)s">%(nostated)s</a>
      </div>
    </div>
  </section>
</main>
""" % {"crumb": crumbs(loc, [(t["home"], u("index.html", loc)),
                             (t["navage"], "")]),
       "h1": E(t["agesh"]), "lede": E(t["agesp"]),
       "ruler": "\n".join(ruler), "note": E(t["agenote"]),
       "tally": age_tally(loc, products, bands),
       "toysh": E(u("toys.html", loc) + "?bands=none"),
       "nostated": E(t["noage"] % num(nostated, loc))}
    return (head(loc, t["agestitle"], t["agesdesc"], "ages.html")
            + bar(loc, "ages.html", "ages") + body
            + footer(loc, shop, cats, bands))


def gift_page(loc, shop, products, cats, bands):
    t = T[loc]

    def group(g, rows, h, p):
        return ('    <div class="qrow">\n      <h2>%s</h2>\n      <p>%s</p>\n'
                '      <div class="chips">%s</div>\n    </div>\n'
                % (E(h), E(p), "".join(rows)))

    q1 = []
    for sl, en, ar, _lo, _hi in C.BANDS:
        if not bands[sl]:
            continue
        lb = ar if loc == "ar" else en
        q1.append('<button class="f" type="button" data-group="bands" '
                  'data-value="%s" data-label="%s" aria-pressed="false">%s'
                  '<span class="n">%s</span></button>'
                  % (E(sl), E(lb), E(lb), E(num(bands[sl], loc))))
    q2 = []
    for cat, c in cats:
        q2.append('<button class="f" type="button" data-group="dist" '
                  'data-value="%s" data-label="%s" aria-pressed="false" '
                  'style="--rule:%s"><span class="dot"></span>%s'
                  '<span class="n">%s</span></button>'
                  % (E(C.slug(cat)), E(dname(cat, loc)),
                     C.DISTRICT.get(cat, "#44566B"), E(dname(cat, loc)),
                     E(num(c, loc))))
    pb = {}
    for p in products:
        pb[p["pband"]] = pb.get(p["pband"], 0) + 1
    q3 = []
    for sl, en, ar, _lo, _hi in C.PRICE_BANDS:
        if not pb.get(sl):
            continue
        lb = ar if loc == "ar" else en
        q3.append('<button class="f" type="button" data-group="pband" '
                  'data-value="%s" data-label="%s" aria-pressed="false">%s'
                  '<span class="n">%s</span></button>'
                  % (E(sl), E(lb), E(lb), E(num(pb[sl], loc))))

    body = """
<main id="main">
  <section class="head-band">
    <div class="wrap">
%(crumb)s      <h1 class="sign">%(h1)s</h1>
      <p class="lede">%(lede)s</p>
    </div>
  </section>

  <section class="quiz">
    <div class="wrap" data-quiz>
%(q1)s%(q2)s%(q3)s      <div class="go-row">
        <button class="btn go" type="button" data-start>%(start)s</button>
        <span class="said" data-said data-none="%(none)s"
              data-dropped="%(dropped)s" data-name-pband="%(nbudget)s"
              data-name-dist="%(ndist)s" data-name-bands="%(nage)s">%(none)s</span>
      </div>
    </div>
  </section>

  <section class="out" data-out hidden>
    <div class="wrap">
      <div class="rhead">
        <p class="rcount">%(outh)s <span data-n>%(all)s</span> %(toysw)s</p>
      </div>
%(grid)s
%(empty)s
    </div>
  </section>
</main>
""" % {"crumb": crumbs(loc, [(t["home"], u("index.html", loc)),
                             (t["navgift"], "")]),
       "h1": E(t["gh"]), "lede": E(t["gp"]),
       "q1": group("bands", q1, t["gq1"], t["gq1p"]),
       "q2": group("dist", q2, t["gq2"], t["gq2p"]),
       "q3": group("pband", q3, t["gq3"], t["gq3p"]),
       "start": E(t["giftcta"]), "none": E(t["gnone"]),
       "dropped": E(t["gdropped"]), "nbudget": E(t["gnbudget"]),
       "ndist": E(t["gndist"]), "nage": E(t["gnage"]),
       "outh": E(t["gouth"]), "toysw": E(t["toysw"]),
       # The shipped values are the whole catalogue and the "nothing chosen"
       # line, never a count of nought: before anyone answers a question the
       # honest state is "all of them", not "no results".
       "all": E(num(len(products), loc)),
       "grid": grid(products, loc),
       "empty": empty(loc, t["gempty"], t["gemptyp"])}
    body = body.replace('<div class="grid" data-grid>',
                        '<div class="grid" data-grid hidden>')
    return (head(loc, t["gtitle"], t["gdesc"], "gift.html")
            + bar(loc, "gift.html", "gift") + body
            + footer(loc, shop, cats, bands))


def saved_page(loc, shop, products, cats, bands):
    t = T[loc]
    body = """
<main id="main">
  <section class="head-band">
    <div class="wrap">
%(crumb)s      <h1 class="sign">%(h1)s</h1>
      <p class="lede">%(lede)s</p>
    </div>
  </section>
  <section class="shelf-sec">
    <div class="wrap">
      <div class="rhead">
        <p class="rcount"><span data-n>0</span> %(savedn)s</p>
      </div>
%(grid)s
      <div class="empty" data-empty>
        <h2 class="sign">%(eh)s</h2>
        <p>%(ep)s</p>
        <div class="cta"><a class="btn go" href="%(toys)s">%(browse)s</a></div>
      </div>
    </div>
  </section>
</main>
""" % {"crumb": crumbs(loc, [(t["home"], u("index.html", loc)),
                             (t["navsaved"], "")]),
       "h1": E(t["sh"]), "lede": E(t["sp"]), "savedn": E(t["savedn"]),
       "grid": grid(products, loc), "eh": E(t["semptyh"]), "ep": E(t["semptyp"]),
       "toys": E(u("toys.html", loc)), "browse": E(t["sbrowse"])}
    body = body.replace('<div class="grid" data-grid>',
                        '<div class="grid" data-grid hidden>')
    return (head(loc, t["stitle"], t["sdesc"], "saved.html",
                 bodyattr=" data-saved-page")
            + bar(loc, "saved.html", "saved") + body
            + footer(loc, shop, cats, bands))


def ordering_page(loc, shop, products, cats, bands, nverified):
    t = T[loc]
    body = """
<main id="main">
  <section class="head-band">
    <div class="wrap">
%(crumb)s      <h1 class="sign">%(h1)s</h1>
      <p class="lede">%(lede)s</p>
    </div>
  </section>
  <section class="quiz">
    <div class="wrap">
      <div class="qrow"><h2>%(o1h)s</h2><p>%(o1p)s</p>
        <div class="cta"><a class="btn go" href="%(shop)s" rel="noopener">%(shoplabel)s</a></div>
      </div>
      <div class="qrow"><h2>%(o2h)s</h2><p>%(o2p)s</p></div>
      <div class="qrow"><h2>%(o3h)s</h2><p>%(o3p)s</p>
        <div class="cta"><a class="btn quiet" href="%(ig)s" rel="noopener">%(iglabel)s</a></div>
      </div>
    </div>
  </section>
</main>
""" % {"crumb": crumbs(loc, [(t["home"], u("index.html", loc)),
                             (t["howorder"], "")]),
       "h1": E(t["oh"]), "lede": E(t["op"]),
       "o1h": E(t["o1h"]),
       "o1p": E(t["o1p"] % (num(nverified, loc), num(len(products), loc))),
       "o2h": E(t["o2h"]), "o2p": E(t["o2p"]),
       "o3h": E(t["o3h"]), "o3p": E(t["o3p"]),
       "shop": E(shop["marketplace"]), "shoplabel": E(t["shoplabel"]),
       "ig": E(IG), "iglabel": E(t["iglabel"])}
    return (head(loc, t["otitle"], t["odesc"], "ordering.html")
            + bar(loc, "ordering.html") + body
            + footer(loc, shop, cats, bands))


def product_page(loc, shop, products, cats, bands, p):
    t = T[loc]
    # full: the record's own name, for the browser title, the share card and
    # the photograph's alt text. name: the same title without a leading copy
    # of the brand, which the facts table prints a line below the headline.
    full = p["name_ar"] if loc == "ar" else p["name"]
    name = p["short_ar"] if loc == "ar" else p["short"]
    cat = p["category"]
    colour = p["colour"]
    pay = p.get("sale_price") or p["price"]
    rows = []

    def row(k, v):
        rows.append("<tr><th>%s</th><td>%s</td></tr>" % (E(k), v))

    if p.get("brand"):
        row(t["fbrandl"], E(p["brand"]))
    row(t["fdistl"],
        '<a class="tag-d" href="%s" style="--rule:%s"><span class="dot"></span>%s</a>'
        % (E(u("d-%s.html" % p["dslug"], loc)), colour, E(dname(cat, loc))))
    label = p["age_ar"] if loc == "ar" else p["age_en"]
    if p["age_kind"] == "range":
        row(t["fagel"], E(t["agerange"] % label))
    elif p["age_kind"] == "min":
        row(t["fagel"], E(t["agemin"] % label))
    if p.get("pieces"):
        row(t["fpieces"], E(num(p["pieces"], loc)))
    if p.get("dimensions"):
        row(t["fdims"], E(p["dimensions"]))
    if p.get("character"):
        row(t["fchar"], E(p["character"]))
    if p.get("sku"):
        row(t["fsku"], '<span class="sku">%s</span>' % E(str(p["sku"])))

    flags = []
    if p["age_kind"] == "none":
        flags.append(t["agemissing"])
    if p.get("corrected"):
        flags.append(t["corrected"])
    if not p["buy"]:
        flags.append(t["buyflag"])

    desc = p["description"]
    fallback = ""
    if loc == "ar":
        if p["desc_ar"]:
            desc = p["desc_ar"]
        else:
            fallback = t["arfallback"]

    buy = ('<a class="btn go" href="%s" rel="noopener">%s</a>'
           % (E(p["buy"]), E(t["buy"]))) if p["buy"] else \
          ('<a class="btn go" href="%s" rel="noopener">%s</a>'
           % (E(shop["marketplace"]), E(t["buyshop"])))

    more = [q for q in products
            if q["category"] == cat and q["id"] != p["id"] and q["img"]][:4]

    shot = ('<img src="img/%s" alt="%s" width="800" height="800">'
            % (E(p["img"]), E(full))) if p["img"] else ""
    frame = ('<div class="frame%s">%s</div>'
             % ("" if p["img"] else " none",
                shot or ('<span>%s</span>' % E(t["nophoto"]))))

    body = """
<main id="main">
  <section class="item">
    <div class="wrap">
      %(frame)s
      <div>
%(crumb)s        <h1 class="sign">%(name)s</h1>
        <div class="pricerow">
          <span class="big">%(price)s</span>%(was)s
        </div>
        <table class="facts">
          <tbody>%(rows)s</tbody>
        </table>
        <div class="desc">
          <h2>%(about)s</h2>
          <p%(dlang)s>%(desc)s</p>
        </div>
%(flags)s        <div class="buy">
          %(buy)s
          <a class="btn quiet" href="%(ig)s" rel="noopener">%(ask)s</a>
          <button class="btn keep" type="button" data-keep="%(id)s"
                  data-word="%(keepword)s" data-on="%(keepon)s"
                  data-off="%(keepoff)s" aria-pressed="false">&#9734; %(keepword)s</button>
        </div>
%(tags)s      </div>
    </div>
  </section>

  <section class="feat" style="--f:%(colour)s">
    <div class="wrap">
      <div class="head">
        <div><h2 class="sign">%(moreh)s</h2></div>
        <a class="btn quiet" href="%(dhref)s">%(seeall)s</a>
      </div>
      <div class="grid">
%(more)s
      </div>
    </div>
  </section>
</main>
""" % {
        "frame": frame,
        "crumb": crumbs(loc, [(t["home"], u("index.html", loc)),
                              (dname(cat, loc), u("d-%s.html" % p["dslug"], loc)),
                              (name, "")]),
        "name": E(name), "price": E(C.money(pay, loc)),
        "was": (' <span class="was">%s</span>' % E(C.money(p["price"], loc)))
               if p.get("sale_price") else "",
        "rows": "".join(rows), "about": E(t["about"]),
        "dlang": ' lang="en" dir="ltr"' if (loc == "ar" and fallback) else "",
        "desc": E(desc),
        "flags": "".join('        <p class="flag">%s</p>\n' % E(f)
                         for f in ([fallback] if fallback else []) + flags),
        "buy": buy, "ig": E(IG), "ask": E(t["ask"]), "id": E(p["id"]),
        "keepword": E(t["keepshort"]),
        "keepon": E("%s: %s" % (t["keepon"], name)),
        "keepoff": E("%s: %s" % (t["keepoff"], name)),
        "tags": ('        <div class="taglist">%s</div>\n'
                 % "".join('<a href="%s?q=%s">%s</a>'
                           % (E(u("toys.html", loc)), E(tag.replace(" ", "+")),
                              E(tag))
                           for tag in (p.get("tags") or [])[:8])
                ) if (loc == "en" and p.get("tags")) else "",
        "colour": colour, "moreh": E(t["more"] % dname(cat, loc)),
        "dhref": E(u("d-%s.html" % p["dslug"], loc)), "seeall": E(t["seeall"]),
        "more": "\n".join(card(q, loc) for q in more),
    }
    d2 = (p["desc_ar"] if (loc == "ar" and p["desc_ar"]) else p["description"])
    return (head(loc, "%s — %s" % (full, "Toy City" if loc == "en" else "توي سيتي"),
                 t["pdesc"] % (full, d2[:120]), page(p["id"]),
                 img=p["img"])
            + bar(loc, page(p["id"])) + body
            + footer(loc, shop, cats, bands))


# ── the run ─────────────────────────────────────────────────────────────────
def stage_images(products):
    """Python, not Copy-Item: PowerShell gives up part way through on the long
    filenames in this set and says nothing about it."""
    os.makedirs(IMG, exist_ok=True)
    want = sorted({p["img"] for p in products if p["img"]})
    done = 0
    for base in want:
        src = os.path.join(PUB_IMG, base)
        dst = os.path.join(IMG, base)
        if os.path.exists(dst):
            done += 1
            continue
        shutil.copyfile("\\\\?\\" + os.path.abspath(src),
                        "\\\\?\\" + os.path.abspath(dst))
        done += 1
    lg = os.path.join(IMG, "_logo.png")
    if not os.path.exists(lg):
        shutil.copyfile(os.path.join(ROOT, "toycity_src", "logo.png"), lg)
    return len(want), done


PUB_IMG = os.path.join(ROOT, "toycity_pub")


def write(name, text):
    # The \\?\ prefix: this workspace's own path is long enough that the
    # Arabic copy of a long product filename passes Windows' 260-character
    # limit, and the open fails with a bare "no such file or directory".
    p = "\\\\?\\" + os.path.abspath(os.path.join(OUT, name))
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    shop, products = C.load(VERIFY)
    cats = C.counts_by_category(products)
    bands = C.counts_by_band(products)
    nverified = sum(1 for p in products if p["buy"])

    os.makedirs(OUT, exist_ok=True)
    want, got = stage_images(products)
    write("site.css", assets.CSS)
    write("rtl.css", assets.RTL_CSS)
    write("app.js", assets.JS)
    with io.open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nDisallow: /\n")

    n = 0
    for loc in LOCS:
        write(u("index.html", loc), home(loc, shop, products, cats, bands))
        write(u("toys.html", loc), all_toys(loc, shop, products, cats, bands))
        write(u("ages.html", loc), ages_index(loc, shop, products, cats, bands))
        write(u("gift.html", loc), gift_page(loc, shop, products, cats, bands))
        write(u("saved.html", loc), saved_page(loc, shop, products, cats, bands))
        write(u("ordering.html", loc),
              ordering_page(loc, shop, products, cats, bands, nverified))
        n += 6
        for cat, _c in cats:
            write(u("d-%s.html" % C.slug(cat), loc),
                  district_page(loc, shop, products, cats, bands, cat))
            n += 1
        for sl, _en, _ar, _lo, _hi in C.BANDS:
            write(u("age-%s.html" % sl, loc),
                  age_page(loc, shop, products, cats, bands, sl))
            n += 1
        for p in products:
            write(u(page(p["id"]), loc),
                  product_page(loc, shop, products, cats, bands, p))
            n += 1

    print("site: %d pages, %d products, %d photographs (%d wanted), "
          "%d Wakilni links verified" % (n, len(products), got, want, nverified))


if __name__ == "__main__":
    main()

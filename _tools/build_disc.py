#!/usr/bin/env python3
"""Rebuilds discography.html (albums + singles) from the data below.
Usage (from the site folder):
  cp _tools/discography_source.html discography.html
  python3 -I _tools/build_disc.py "$PWD"
  python3 -I _tools/a11y_pages.py "$PWD"
Then re-apply the stylesheet version number. sg.json holds Tom Lawrie's notes; trims.py the removed sale remarks."""
import re, sys, html, os, json

SITE = sys.argv[1]
esc = lambda s: html.escape(s, quote=True)

def tracks(page):
    # track lists are stored in tracklists.json (taken from the old pop-up track-list pages)
    data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tracklists.json')))
    return data[page]

# ---------------- Albums (Eddie's own; compilations marked) ----------------
ALBUMS = [
    # year, title, label/format, cover, tracklist page, notes page, compilation?
    (2007, "Saints, Let's Go Marching On In", "Bo-Sound 1256 (CD)", "thumb_saints.jpg", "saints.html", None, False),
    (2001, "We Come to Party", "Bo-Sound 002 (CD)", "thumb_we_come_to_party.jpg", "we_come_to_party.html", None, False),
    (1998, "Nine Yards of Funk", "Bo-Sound (CD)", "thumb_nine_yards_of_funk.jpg", "nine_yards_of_funk.html", None, False),
    (1997, "A Shoot From the Root", "Soulciety me00452 (CD)", None, "a_shoot_from_the_root.html", "asftr_rec_notes.html", False),
    (1997, "Eddie Bo Hole In It", "Soulciety me00673", None, None, None, False),
    (1997, "The Best of Eddie Bo", "Hubbub HUBCD16", None, None, None, True),
    (1996, "Back Up This Train", "BO4596 (CD)", None, "back_up_this_train.html", "but_rec_notes.html", False),
    (1995, "New Orleans Solo Piano", "Night Train 7025", "thumb_solo.jpg", "new_orleans_solo_piano.html", None, False),
    (1993, "Eddie Bo New Orleans Piano Riffs for DJs", "Tuff City 3001 (CD)", None, None, None, False),
    (1992, "Brink of A New Day", "Eboville 101 (cassette only)", None, None, None, False),
    ("1990s", "Eddie Bo and Friends", "Bo-Sound", None, None, None, False),
    (1988, "Check Mr. Popeye", "Rounder 2077 (CD/LP)", None, None, None, True),
    (1988, "Vippin and Voppin", "Charly (LP)", None, None, None, True),
    (1984, "Watch For The Coming", "Bo-Sound (LP)", None, None, None, False),
    (1979, "Another Side of Eddie Bo", "Bo-Sound (LP)", None, None, None, False),
]

# ---------------- Eddie Bo singles, by label (labels in rough career order) ----------------
# (artist credit if not plain "Eddie Bo", A-side, B-side or None, catalog no. or None, year or None, note)
EB = [
 ("Ace", [
   ("Little Bo", "Baby", "So Glad", "Ace 501", None, None),
   (None, "I'm So Tired", "We Like Mambo", "Ace 515", None, None),
   (None, "I Love To Rock n' Roll", "I'll Keep On Trying", "Ace 555", 1958, None)]),
 ("Apollo", [
   (None, "I'm Wise", "Happy Tears", "Apollo 486", None, None),
   (None, "Please Forgive Me", "I'll Be Satisfied", "Apollo 496", None, None),
   (None, "My Heart Was Meant For You", "I Cry Oh", "Apollo 499", 1956, None),
   (None, "Hey Bo", "Tell Me Why", "Apollo 504", 1956, None),
   (None, "Too Much Of A Good Thing", "Dearest One", "Apollo 509", 1956, None)]),
 ("Chess / Checker", [
   (None, "Oh-Oh", "My Dearest Darling", "Chess 1698", 1957, None),
   (None, "Indeed I Do", "Every Day and Every Night", "Checker 877", 1957, None),
   (None, "Walk That Walk", None, "Chess", 1957, None),
   (None, "Hip Hip Hooray", None, "Chess", 1957, None),
   (None, "You're The Only One", "You're With Me", "Chess 1833", 1962, None),
   (None, "Fare Thee Well", "Let's Let It Roll", "Chess 1900", 1963, None)]),
 ("Ric", [
   (None, "I Need Someone", "Hey There Baby", "Ric 962", 1959, None),
   (None, "You Got Your Mojo Working", "Everybody Knows", "Ric 964", 1959, None),
   (None, "Tell It Like It Is", "Every Dog Got His Day", "Ric 969", 1960, None),
   (None, "Ain't It The Truth Now", "Warm Daddy", "Ric 974", 1960, None),
   (None, "It Must Be Love", "What A Fool I've Been", "Ric 977", 1960, None),
   (None, "Dinky Doo", "Everybody, Everything Needs Love", "Ric 981", 1961, None),
   (None, "I Got To Know", "Bless Your Darling", "Ric 985", 1962, None),
   (None, "Check Mr. Popeye", "Now Let's Popeye Pt. II", "Ric 987", 1961, None),
   (None, "Baby I'm Wise", "Roamin-itis", "Ric 989", 1962, None),
   (None, "I'll Do Anything", None, None, 1959, "unreleased at the time"),
   (None, "Ain't You Ashamed", None, None, 1961, "unreleased at the time")]),
 ("Capitol", [
   (None, "Dinky Doo", "Everybody, Everything Needs Love", "Capitol 4617", 1961, None),
   ("Eddie Bo & Inez Cheatham", "Lover & A Friend", "If I Had To Do It Over", "Capitol 2150", None, None)]),
 ("Swan", [
   (None, "Check Mr. Popeye", "Now Let's Popeye", "Swan 4099", 1962, None)]),
 ("Rip", [
   (None, "Bless Us All", "When You Cry Your Heart Out", "Rip", 1962, None),
   (None, "Mo-Jo", "Let's Limbo", "Rip 154", 1962, None),
   (None, "You're The Only One", "You're With Me", "Rip 156", 1962, None),
   (None, "I Just Keep Rolling", None, "Rip", 1962, None),
   (None, "Woman", "Temptation", "Rip 159", 1963, None),
   (None, "Tee Na Na", "Mama Said", "Rip 160", 1963, None)]),
 ("Arrow", [
   (None, "Fare Thee Well", "Let's Let It Roll", "Arrow 711", 1963, None)]),
 ("At Last", [
   (None, "Te Na Na Na Nay", "Twinkle Toes", "At Last 1005", 1963, None),
   (None, "Hold Me Now", "I Found A Little Girl", "At Last 1006", 1963, None)]),
 ("Cinderella", [
   (None, "Shake, Rock & Soul", "Reassure Me", "Cinderella 1203", 1963, None),
   (None, "Just Like A Monkey", "Have Mercy On Me", "Cinderella 1205", None, None)]),
 ("Blue Jay", [
   (None, "Gotta Have More", "Come To Me", "Blue Jay 154", 1964, None),
   (None, "Fight It", "River Of Tears", "Blue Jay 155", None, None),
   (None, "Fee-Fie-Jum-Bo-Li", "Danger", "Blue Jay 156", None, None),
   (None, "Our Love Will Never Falter", "Lucky In Love", "Blue Jay 157", None, None)]),
 ("Nola", [
   (None, "A Heap See (But A Few Know)", "You Are Going To Be Somebody's Fool Too", "Nola 704", None, None)]),
 ("Seven B", [
   (None, "What You Gonna Do", "Fallin' In Love Again", "Seven B 7002", 1966, None),
   (None, "Let Our Love Begin", "From This Day On", "Seven B 7005", 1966, None),
   (None, "Since I Found You", None, "Seven B", 1966, None),
   (None, "His Love For Me", None, "Seven B", 1967, None),
   (None, "Key To My Heart", None, "Seven B", 1967, None),
   (None, "Just Friends", "Fence Of Love", "Seven B 7008", 1967, None),
   (None, "All I Ask Of You", "Skate It Out", "Seven B 7011", 1967, None),
   (None, "S.G.B. (Stone Graveyard Business)", "Solid Foundation", "Seven B 7015", 1967, None),
   ("Eddie Bo & Inez Cheatham", "Lover & A Friend", "If I Had To Do It Over", "Seven B 7017", 1967, None)]),
 ("Scram", [
   (None, "That Certain Someone", "Love Has Been Good", "Scram 116", None, None),
   (None, "Hook & Sling Pt. 1", "Pt. 2", "Scram 117", 1969, None),
   (None, "If It's Good To You, It's Good For You Pt. 1", "Pt. 2", "Scram 119", 1969, None)]),
 ("Knight", [
   ("Eddie Bo & The Soul Finders", "The Rubber Band Pt. 1", "Pt. 2", "Knight 303", 1970, None)]),
 ("Bo-Sound / Action", [
   (None, "Check Your Bucket Pt. 1", "Pt. 2", "Bo-Sound 5551", 1970, None),
   (None, "Check Your Bucket Pt. 1", "Pt. 2", "Action 4609", None, None),
   (None, "Check Yu Bucket", None, "Grimm Ben", None, "Jamaican issue"),
   (None, "Getting To The Middle Pt. 1", "Pt. 2", "Bo-Sound 5555", None, None),
   (None, "We're Doin' It (Thang) Pts. 1 & 2", None, "Bo-Sound 5005/5006", None, None),
   (None, "Can You Handle It", "Don't Turn Me Loose", "Bo-Sound 5116", None, None),
   (None, "Showdown", "Good Enough To Keep", "Bo-Sound 1555/56", None, None),
   ("Eddie Bo & The Chain Gang", "Disco Party Pt. 1", "Pt. 2", "Bo-Sound 55", None, None),
   (None, "When Your Fingers On The Funk", "The Sun Shines Down", "Bo-Sound 55379", None, None)]),
]

# ---------------- Records for other artists, by label ----------------
OTHERS = [
 ("Ace", [("Al Collins & Orchestra", "I Got The Blues For You Baby", "Shuckin' Stuff", "Ace 500")]),
 ("Alon", [("Skip Easterling", "The Grass Is Greener", "Keep The Fires Burning", "Alon 9033"),
           ("Skip Easterling", "Just One More Time", "He's Got The Whole World In His Hands", "Alon 9034")]),
 ("Atlantic", [('"Candy" Phillips', "Timber Pts. 1 & 2", None, "Atlantic 2290")]),
 ("Backbeat", [("Barbara Favorite", "Two Way Radio", "Then I'll Be True", "Backbeat 585")]),
 ("Big 9", [("Inell Young", "The Next Ball Game", "Part Of The Game", "Big 9 1001/1002")]),
 ("Blue Jay", [("Tommy Ridgley", "Pretty Little Mama", "Call On My Baby", "Blue Jay 158")]),
 ("Bo-Sound", [("Marilyn Barbarin", "Reborn", "Believe Me", "Bo-Sound 105/106")]),
 ("Busy-B", [("Inell Young", "I've Never Considered", "His Love For Me", "Busy-B Zap3")]),
 ("Canyon / Fireball", [("Chuck Carbo", "Can I Be Your Squeeze", "Take Care Of Your Homework, Friend", "Canyon 47 / Fireball 2005")]),
 ("Capitol", [("The Bobby Williams Group", "Boogaloo Mardi Gras Pt. 1", "Pt. 2", "Capitol 2201")]),
 ("Cinderella", [("Tommy Ridgley", "No One But You", "The Goose", "Cinderella 1204")]),
 ("Dillon", [("Arthur Dillon", "Funcky Cricket", "Kiss Tomorrow Goodbye", "Dillon 0105")]),
 ("Eon", [("Lisa Page", "Tomorrow May Never Come", "Checking Out", "Eon 102")]),
 ("Federal / Hot Hit", [("James K-Nine", "Counting Tear Drops", "Live It Up", "Federal 12572 / Hot Hit 1919")]),
 ("Fun", [("Lil Snook", "Cheetah", "Sweetness", "Fun 303"),
          ("Joyce Harris", "Baby, Baby, Baby", "How Long (Can I Hold Back My Tears)", "Fun 305")]),
 ("Future Stars", [("Matilda Jones", "Wrong Too Long", "Part Of The Game", "Future Stars 1002")]),
 ("GNP Crescendo", [("Oliver Morgan", "Who Shot The La La", None, "GNP Crescendo")]),
 ("Gold Cup", [("The Explosions", "Hip Drop Pt. 1", "Pt. 2", "Gold Cup 0005"),
               ("The Explosions", "Jockey Ride Pt. 1", "Pt. 2", "Gold Cup 555"),
               ("The Explosions feat. Juanita Brooks", "Garden Of Four Trees", "Teach Me", "Gold Cup 0905/0906")]),
 ("Gone", [("Johnny Adams", "Going To The City", "I'm Grateful", "Gone 5147")]),
 ("House of the Fox / Pye", [("Curley Moore & The Cool Ones", "Shelley's Rubber Band", "Funky Yeah", "House of the Fox 1934 / Pye International 25570"),
                             ("The Soul Lifters", "Hot Funky And Sweaty", "Brothers And Sisters", "House of the Fox 1935")]),
 ("Instant", [("Art Neville", "Hook Line And Sinker", "Buy Me A Rainbow", "Instant 3276"),
              ("Chris Kenner", "I'm Lonely Take Me", "Cinderella", "Instant 3277"),
              ("Chris Kenner", "All Night Rambler Pts. 1 & 2", None, "Instant 3280"),
              ("The Rainbows", "Key To My Heart", "Good Thing Goin'", "Instant 3291"),
              ("Lee Bates", "Sittin' On The Dock Of The Bay", "Key To My Heart", "Instant 3321")]),
 ("Janus", [("Doug Anderson", "Mama Here Comes The Preacher", "I Won't Cry (I'll Just Laugh Myself To Death)", "Janus 153")]),
 ("Johen", [("Tommy Ridgley", "I Want Some Money Baby", "All My Love Belongs To You", "Johen 9200")]),
 ("Nola", [("Betty Taylor", "You're A Winner", "I'm Going Home", "Nola 705"),
           ("Marie Boubarere", "I'm Going Home", "I Know", "Nola 731")]),
 ("Orbitone", [("David Robinson", "I Care For You", "I Like It Like It Is", "Orbitone 1001/1002"),
               ("David Robinson", "I'm A Carpenter Pt. 1", "Pt. 2", "Orbitone 1055")]),
 ("Power / Power-Pac", [("Mary Jane Hooper", "Harper Valley PTA", "That's How Strong Love Is", "Power 2051"),
                        ('Walter "Wolfman" Washington', "Mary Jane", "Goody Man", "Power 2052"),
                        ("Mary Jane Hooper", "I've Got Reasons", "Teach Me", "Power 2053"),
                        ("Errol Chandler", "Lonely Place", "What Have I Done", "Power-Pac 2054"),
                        ("Mary Jane Hooper", "I've Got What You Need Pt. 1", "Pt. 2", "Power-Pac 2055")]),
 ("Ram", [("Percy Stone & The Explosions", "Spreading Love", "Chained", "Ram")]),
 ("Ric", [("Tommy Ridgley", "Is It True", "Let's Try And Talk It Over", "Ric 968"),
          ("Johnny Adams", "Let The Wind Blow", "Someone For Me", "Ric 971"),
          ("Tommy Ridgley", "Please Hurry Home", "Do You Remember", "Ric 973"),
          ("Martha Nelson", "I Don't Talk Too Much", "Bless You Darling", "Ric 975"),
          ("Tommy Ridgley", "In The Same Old Way", "The Girl From Kooka Monga", "Ric 984"),
          ("Tommy Ridgley", "My Ordinary Girl", "She's Got What It Takes", "Ric 990"),
          ("Johnny Adams", "Tra-La-La", "Showdown", "Ric 992")]),
 ("Ridge-Way", [("Tommy Ridgley", "Spreading Love", "Live", "Ridge-Way 0005/0006")]),
 ("Rip", [("Bobby Mitchell", "You Got The Nerve", "Walking In Circles", "Rip 576")]),
 ("Ron / Ronn", [("Robert Parker", "All Night Long Pts. 1 & 2", None, "Ron 327"),
                 ("Irma Thomas", "Don't Mess With My Man", "Set Me Free", "Ron 328"),
                 ("Irma Thomas", "A Good Man", "I May Be Wrong", "Ron 330"),
                 ("Martha Carter", "I'm Through Crying", "Nobody Knows (How I Feel About You)", "Ron 336"),
                 ("Martha Carter", "You Can If You Think You Can", "One Man's Woman", "Ron 339"),
                 ("Warren Lee", "Unemployed", "The Uh Huh", "Ron 345"),
                 ("Martha Carter", "Then I'll Believe", "You Shall Not Be Moved", "Ron 346"),
                 ("Johnny Adams", "Lonely Drifter", "I Want To Do Everything For You", "Ron 995"),
                 ("Tommy Ridgley", "In The Same Old Way", "I'm Not The Same Person", "Ronn 36")]),
 ("Scram", [("Soul Powers / Assumarks Derfla", "Soul Power", "Do The Crawfish", "Scram 112"),
            ("Sonny Jones", "Stolen Moments", "Seven Days", "Scram 114"),
            ("Sonny Jones", "Cissy Walk Pt. 1", "Pt. 2", "Scram 115"),
            ('Walter "Wolfman" Washington', "Pony Express Pt. 1", "Pt. 2", "Scram 118")]),
 ("Seven B / London", [("Roger & The Gypsies", "Pass The Hatchet Pts. 1 & 2", None, "Seven B 7001"),
                       ("Roger & The Gypsies", "Paseme El Hatcha", None, "London 5093"),
                       ("Oliver Morgan", "Roll Call", "Sure Is Nice", "Seven B 7003"),
                       ("Eddie Lang", "Something Within Me", "Love I Have For You", "Seven B 7006"),
                       ("Oliver Morgan", "The La La Man Pts. 1 & 2", None, "Seven B 7007"),
                       ("Pat Brown", "Good Got To Suffer For The Bad", "He's A Wonderful Guy", "Seven B 7009"),
                       ("Oliver Morgan", "What's Good To You Pt. 1", "Pt. 2", "Seven B 7012"),
                       ("The Crescents", "I'll Make A Vow", "Come Back, Baby", "Seven B 7013"),
                       ("Eddie Lang", "Sad One", "Souling", "Seven B 7014"),
                       ("Bobby Williams Group", "Boogaloo Mardi Gras Pt. 1", "Pt. 2", "Seven B 7018"),
                       ("Barbara George", "Something You Got", "Satisfied With Your Love", "Seven B 7019"),
                       ("Roy Ward", "Horse With A Freeze Pts. 1 & 2", None, "Seven B 7020"),
                       ("Little Buck", "Little Boy Blue", "Whisper My Name", "Seven B 7031")]),
 ("Soundex", [("Warren Lee", "Anna (Stay With Me)", "You'll Be Sorry Someday", "Soundex 603")]),
 ("Three Oaks", [('Walter "Wolfman" Washington', "Heavenly Vibrations (You Give Me)", "Sun Ain't Gonna Shine", "Three Oaks 100")]),
 ("Tra-Mo", [("Al Pinkstone Jr.", "I Look I See", "You're Not There", "Tra-Mo 102")]),
 ("Tune-Kel", [("Sonny Jones", "Suffering", "You Got The Power", "Tune-Kel")]),
 ("World Pacific", [("Mary Jane Hooper", "That's How Strong Love Is", "I Feel A Hurt", "World Pacific")]),
]
OTHERS = [o for o in OTHERS if o[1]]

def sides(a, b):
    s = '&ldquo;%s&rdquo;' % esc(a)
    if b:
        s += ' / &ldquo;%s&rdquo;' % esc(b)
    return s

# ---------------- HTML ----------------
alb = []
for (yr, title, fmt, cover, tl, notes, comp) in ALBUMS:
    img = ('<img src="images/covers/%s" width="60" height="60" alt="">' % cover) if cover else '<span class="album_nocover">&#9835;</span>'
    tag = ' <span class="disc_tag">compilation</span>' if comp else ''
    extra = ''
    if tl:
        items = ''.join('<li>%s</li>' % esc(t) for t in tracks(tl))
        extra += '<details class="disc_tracks"><summary>Track list</summary><ol>%s</ol></details>' % items
    if notes:
        extra += '<a class="disc_notes" href="discography/%s">Eddie&rsquo;s recording notes</a>' % notes
    alb.append('''				<li class="album">
					<div class="album_cover">%s</div>
					<div class="album_info">
						<span class="album_year">%s</span>
						<strong>%s</strong>%s<br>
						<span class="album_label">%s</span>
						%s
					</div>
				</li>''' % (img, yr, esc(title), tag, esc(fmt), extra))

# ---------------- Tom Lawrie's notes, label scans and label histories ----------------
import json, shutil
SG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sg.json')))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trims import TRIMS
for _p in SG.values():
    for _r in _p['releases']:
        notes = []
        for t in _r['notes']:
            for o, n in TRIMS:
                t = t.replace(o, n)
            t = re.sub(r'\s{2,}', ' ', t).strip()
            if t and t != '.':
                notes.append(t)
        _r['notes'] = notes
SGDIR = os.path.join(SITE, 'discography-2')
IMGDIR = os.path.join(SITE, 'images', 'labels')
os.makedirs(IMGDIR, exist_ok=True)
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
cat_idx, title_idx = {}, {}
for pg, pdata in SG.items():
    for r in pdata['releases']:
        r['page'] = pg
        h = r['heading']
        for t in re.findall(r'"\s*([^"]+?)\s*"', h):
            title_idx.setdefault(norm(t), []).append(r)
        for c in h.split('"')[-1].split('/'):
            c = norm(c)
            if re.search(r'\d', c):
                cat_idx.setdefault(c, []).append(r)

def find(cat, a, b=None):
    found = []
    for part in (cat or '').split('/'):
        k = norm(part)
        if k and re.search(r'\d', k):
            for r in cat_idx.get(k, []):
                if r not in found:
                    found.append(r)
    if not found:
        cands = title_idx.get(norm(a), []) + (title_idx.get(norm(b), []) if b and not b.startswith('Pt') else [])
        lab = norm((cat or '').split('/')[0])
        best = [r for r in cands if lab and lab in norm(r['heading'].split('"')[-1])]
        found = (best or cands)[:1]
    return found

copied = set()
def scan(path):
    # label scans already live in images/labels; only copy if one is missing and the old mirror is present
    name = os.path.basename(path)
    dest = os.path.join(IMGDIR, name)
    if name not in copied and not os.path.exists(dest) and os.path.exists(os.path.join(SGDIR, path)):
        shutil.copyfile(os.path.join(SGDIR, path), dest)
    copied.add(name)
    return 'images/labels/' + name

def more(releases):
    if not releases:
        return ''
    imgs, paras = [], []
    for r in releases:
        desc = re.sub(r'\s+', ' ', r['heading'].replace('"', '')).strip()
        n = len(r['images'])
        imgs += ['<img src="%s" width="175" height="175" loading="lazy" alt="%s">'
                 % (scan(im), esc('Record label: ' + desc + ((' (side %d of %d)' % (k + 1, n)) if n > 1 else '')))
                 for k, im in enumerate(r['images'])]
        if len(releases) > 1:
            paras.append('<p class="note_head">%s</p>' % esc(r['heading']))
        paras += ['<p>%s</p>' % esc(t) for t in r['notes']]
    return ('<details class="single_more"><summary>Notes%s</summary>%s%s<p class="note_by">&mdash; Tom Lawrie, <em>Soul Generation</em></p></details>'
            % (' &amp; label scans' if imgs else '', ('<div class="label_scans">%s</div>' % ''.join(imgs)) if imgs else '', ''.join(paras)))

shown_intros = set()
def intro_for(pages):
    out = []
    for pg in pages:
        if pg in shown_intros:
            continue
        shown_intros.add(pg)
        paras = list(SG[pg]['intro'])
        if not paras:
            continue
        # drop the page's own title ("Ace Records", "RIC", "ALON"...) from the front
        txt = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'disc', pg + '.txt')).read().splitlines()
        title = txt[txt.index('Help') + 1].strip() if 'Help' in txt else ''
        if title and paras[0].startswith(title):
            paras[0] = paras[0][len(title):].strip()
        paras = [x for x in paras if len(x) > 40]
        out += paras
    if not out:
        return ''
    return '<div class="label_intro">%s<p class="note_by">&mdash; Tom Lawrie, <em>Soul Generation</em></p></div>' % ''.join('<p>%s</p>' % esc(x) for x in out)

used = []
def eb_rows(rows):
    out, pages = [], []
    for (artist, a, b, cat, yr, note) in rows:
        rel = find(cat, a, b)
        used.extend(rel)
        pages += [r['page'] for r in rel if r['page'] not in pages]
        who = '<span class="single_artist">%s</span> ' % esc(artist) if artist else ''
        meta = [x for x in (esc(cat) if cat else '', str(yr) if yr else '', esc(note) if note else '') if x]
        out.append('<li>%s%s<span class="single_meta">%s</span>%s</li>' % (who, sides(a, b), ' &middot; '.join(meta), more(rel)))
    return ''.join(out), pages

eb = []
for label, rows in EB:
    items, pages = eb_rows(rows)
    eb.append('<details class="label_group"><summary>%s <span class="count">%d</span></summary>%s<ul class="singles">%s</ul></details>'
              % (esc(label), len(rows), intro_for(pages), items))

ot = []
for label, rows in OTHERS:
    items, pages = eb_rows([(ar, a, b, cat, None, None) for (ar, a, b, cat) in rows])
    ot.append('<details class="label_group"><summary>%s <span class="count">%d</span></summary>%s<ul class="singles">%s</ul></details>'
              % (esc(label), len(rows), intro_for(pages), items))

unused = [r['heading'] for p in SG.values() for r in p['releases'] if r not in used]
print('Tom entries not shown:', unused)
print('scans copied:', len(copied))

n_eb = sum(len(r) for _, r in EB); n_ot = sum(len(r) for _, r in OTHERS)

body = '''			<h3>Eddie Bo&rsquo;s discography*</h3>
			<p class="disc_jump"><a href="#albums">Albums</a> &middot; <a href="#singles">Singles</a> &middot; <a href="#others">Records for other artists</a></p>
%%INTRO%%
			<h2 id="albums" class="disc_section">Albums</h2>
			<ul class="album_list">
%s
			</ul>

			<h2 id="singles" class="disc_section">Singles</h2>
			<p>Eddie recorded for dozens of New Orleans labels. These singles listings, notes and label scans come from the research of Tom Lawrie and his <em>Soul Generation</em> Eddie Bo discography &mdash; with our thanks, Tom! Tap a label to see its singles (%d in all), then tap &ldquo;Notes&rdquo; under any single to read more.</p>
			%s

			<h2 id="others" class="disc_section">Records for other artists</h2>
			<p>Eddie also wrote, produced, arranged or played on records by many other New Orleans artists. These are some of them (%d singles).</p>
			%s

''' % ('\n'.join(alb), n_eb, '\n\t\t\t'.join(eb), n_ot, '\n\t\t\t'.join(ot))

page = open(os.path.join(SITE, 'discography.html'), encoding='latin-1').read()
start = page.index('<h3>Eddie Bo\'s discography*</h3>')
tstart = page.index('<table width="100%" border="0" cellspacing="1" class="discography">')
intro = page[page.index('</h3>', start) + 5:tstart]
intro = intro.replace('&amp;post_type=product&ScrollAction=Page+1&SingleCat=1', '&amp;post_type=product')
tend = page.index('</table>', tstart) + len('</table>')
body = body.replace('%INTRO%', intro.rstrip() + '\n')
page = page[:start] + body + page[tend:]
# the pop-up track list scripts are no longer needed
page = re.sub(r'\s*<script type="text/javascript" src="js/common.js"></script>\s*<script type="text/javascript" src="js/subModal.js"></script>\s*<link rel="stylesheet" type="text/css" href="css/popup.css" />', '', page)
page = page.encode('ascii', 'xmlcharrefreplace').decode('ascii')
open(os.path.join(SITE, 'discography.html'), 'w', encoding='latin-1').write(page)
print('albums', len(ALBUMS), 'eddie singles', n_eb, 'other', n_ot)

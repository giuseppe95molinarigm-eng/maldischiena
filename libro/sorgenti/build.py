import re, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fixes import FIX

W = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(W, "raw.txt")).read()

# ---------------------------------------------------------------- text fixes
missing = []
for a, b in FIX:
    if a not in raw:
        missing.append(a[:60])
    raw = raw.replace(a, b)
if missing:
    print("FIX NOT FOUND:", *missing, sep="\n  ")

# ---------------------------------------------------------------- parse
blocks = []
page = 0
for line in raw.splitlines():
    m = re.match(r"<!-- p(\d+) -->", line)
    if m:
        page = int(m.group(1)); continue
    if "| " not in line:
        continue
    tag, txt = line.split("| ", 1)
    blocks.append([tag, txt.strip(), page])

# ---------------------------------------------------------------- figures
FIG = {
 "p12_1": ("p12_1.jpg", "L'evoluzione della postura: dal quadrupede all'uomo moderno sedentario."),
 "p16_1": ("p16_1.jpg", "Malattie professionali denunciate all'INAIL nel 2023: le patologie muscoloscheletriche sono la prima causa."),
 "p18_1": ("p18_1.jpg", "La colonna vertebrale: regioni, curve fisiologiche, vertebra lombare e disco intervertebrale."),
 "p20_1": ("p20_1_v3.jpg", "La lordosi cervicale normale e la sua riduzione (rettilineizzazione)."),
 "p20_2": None,
 "p20_3": ("p20_3.jpg", "L'ipercifosi dorsale, la cosiddetta 'gobba'.", "small"),
 "p21_1": ("p21_1_v3.jpg", "Le tre condizioni della lordosi lombare: normale, ridotta (retroversione) e aumentata (anteroversione).", "w88"),
 "p31_1": ("p31_1_v3.jpg", "La postura tipica di chi trascorre molte ore seduto."),
 "p32_1": ("p32_1.jpg", "Gli effetti della postura da scrivania sulle diverse strutture del corpo.", "w80"),
 "p33_1": None,  # richiesto dall'autore: le due figure erano quasi identiche
 "p33_2": [("p33_smartphone.jpg", "Sovraccarico cervicale: pochi gradi di flessione del capo moltiplicano il carico sulla colonna."),
           ("p33_curve.jpg", "La curva cervicale: lordosi normale e inversione della lordosi (cifosi cervicale).", "w80")],
 "p34_1": ("p34_1.jpg", "Lo squilibrio tra psoas (flessore dell'anca) e grande gluteo (estensore dell'anca)."),
 "p36_1": ("p36_1.jpg", "I muscoli più coinvolti nello stress cronico."),
 "p39_1": ("p39_1.jpg", "Ernia discale L3-L4 massiva con sindrome della cauda equina."),
 "p40_1": ("p40_1.jpg", "La stenosi del canale vertebrale lombare e le sue cause principali."),
 "p41_1": ("p41_scoliosi_v3.jpg", "I gradi della scoliosi, dalla colonna in asse alle deviazioni più severe."),
 "p41_2": None,
 "p42_1": ("p42_1.jpg", "Osso sano e osso osteoporotico; la MOC è l'esame per misurare la densità ossea.", "w80"),
 "p52_1": None,  # richiesto dall'autore
 "p54_1": None, "p55_1": None, "p56_1": None,
 "p55_2": ("p55_2.jpg", "Retrazione del mento (chin tuck): posizione di partenza e allungamento.", "w80"),
 "p57_1": ("p57_1.jpg", "Il diaframma, il principale muscolo della respirazione."),
 "p58_1": ("p58_1_v3.jpg", "Dormire sulla schiena con un cuscino sotto le ginocchia, e le posizioni da evitare."),
 "p59_1": ("p59_1.jpg", "Dormire sul fianco: la posizione corretta con l'aiuto dei cuscini.", "w88"),
 "p60_1": ("p60_1.jpg", "Il materasso e il guanciale: il supporto giusto per una schiena sana."),
 "p61_1": ("p61_1.jpg", "Sollevare i pesi correttamente: il modo sbagliato e quello corretto, passo dopo passo."),
 "p66_1": "SCOLIOSI",
 "p67_1": "SPONDILO",
 "p74_1": None, "p75_1": None, "p76_1": None, "p77_1": None, "p78_1": None, "p79_1": None,
 "p80_1": None, "p81_1": None, "p82_1": None, "p83_1": None, "p84_1": None, "p85_1": None,
 "p86_1": None, "p87_1": None, "p88_1": None, "p89_1": None, "p90_1": None, "p91_1": None, "p92_1": None,
 "p95_1": "FOAM",
}
P = lambda pre, n: [f"{pre}{i}.jpg" for i in range(1, n + 1)]
PHOTOS = {
 "SED": [("Allungamento degli estensori lombari in posizione seduta: posizione di partenza e ginocchio portato al petto.",
          [("c_sed1.jpg", "Partenza"), ("c_sed2.jpg", "Ginocchio al petto")])],
 "ROT": [("Rotazione lombosacrale in decubito: posizione di partenza e ginocchia lasciate cadere da un lato e dall'altro, con le spalle a terra.",
          [("c_rot1.jpg", "Partenza"), ("c_rot2.jpg", "Rotazione"), ("c_rot3.jpg", "Lato opposto")])],
 "GAT": [("Gatto-cammello: fase del gatto (schiena arrotondata verso il soffitto) e fase del cammello (schiena inarcata verso il pavimento).",
          [("c_gat1.jpg", "Gatto"), ("c_gat2.jpg", "Cammello")])],
 "FLE": [("Stretching dei flessori dell'anca in affondo: posizione di partenza, allungamento e variante con il braccio sollevato.",
          [("c_fle1.jpg", "Partenza"), ("c_fle2.jpg", "Allungamento"), ("c_fle3.jpg", "Variante")])],
 "COS": [("Stretching dei muscoli posteriori della coscia: tallone sulla sedia e inclinazione in avanti a schiena dritta.",
          [("c_cos1.jpg", "Partenza"), ("c_cos2.jpg", "Allungamento")])],
 "NEU": [("Ricerca della posizione neutra in posizione supina: dalla massima antiversione (arco lombare accentuato) alla massima retroversione (lombare appiattita a terra); la posizione neutra è circa a metà.",
          [("c_neu1.jpg", "Antiversione"), ("c_neu2.jpg", "Neutra"), ("c_neu3.jpg", "Retroversione")])],
 "T1": [("Test di flessione in avanti.", [("c_tfl.jpg", "Flessione in avanti")])],
 "T2": [("Test di estensione lombare da prono.", [("c_tes.jpg", "Estensione")])],
 "T3": [("Test di rotazione toracica in quadrupedia.", [("c_tro.jpg", "Rotazione")])],
 "T4": [("Test di apertura dell'anca in affondo.", [("c_tap.jpg", "Apertura dell'anca")])],
 "T5": [("Test di mobilità della caviglia.", [("c_tca.jpg", "Mobilità della caviglia")])],
 "FBD": [("Test di quadrupedia bilanciata: dalla quadrupedia si sollevano braccio e gamba opposti, con il bacino fermo.", [("c_qb1.jpg", "Partenza"), ("c_qb2.jpg", "Braccio e gamba sollevati")])],
 "FPG": [("Test del ponte glutei: posizione di partenza e bacino sollevato.", [("c_pg1.jpg", "Partenza"), ("c_pg2.jpg", "Ponte glutei")])],
 "FSQ": [("Test dello squat: discesa a 90° con la curva lombare mantenuta e le ginocchia in linea con le punte dei piedi.", [("c_sq.jpg", "Squat")])],
 "TR": [("Livello 1, esercizio 1 – Attivazione del trasverso: posizione supina e contrazione del trasverso nell'espirazione.",
         [("c_tr1.jpg", "Posizione supina"), ("c_tr2.jpg", "Contrazione")])],
 "PG": [("Esercizio 2 – Ponte glutei base: posizione di partenza e sollevamento del bacino.",
         [("c_pg1.jpg", "Partenza"), ("c_pg2.jpg", "Ponte glutei")])],
 "PGM": [("Ponte glutei, progressione: la versione monopodalica.", [("c_pg3.jpg", "Monopodalico")])],
 "GC": [("Esercizio 4 – Gatto-cammello: posizione neutra, fase del gatto e fase del cammello.",
         [("c_gc1.jpg", "Neutra"), ("c_gc2.jpg", "Gatto"), ("c_gc3.jpg", "Cammello")])],
 "BD1": [("Esercizio 3 – Bird dog: posizione di partenza in quadrupedia ed estensione del braccio e della gamba opposti.",
          [("c_bd1.jpg", "Partenza"), ("c_bd2.jpg", "Estensione")])],
 "BD2": [("Bird dog, errori comuni: rotazione del bacino verso il lato della gamba estesa e gamba sollevata troppo in alto, con estensione lombare eccessiva.",
          [("c_bde1.jpg", "Bacino ruotato"), ("c_bde2.jpg", "Gamba troppo alta")])],
 "BD3": [("Bird dog, progressione con rowing: il gomito va verso il ginocchio senza appoggiare a terra, poi braccio e gamba si riestendono.",
          [("c_bdr1.jpg", "Gomito al ginocchio"), ("c_bdr2.jpg", "Riestensione")])],
 "RT1": [("Esercizio 5 – Rotazione toracica seduta: posizione di partenza e rotazione verso i due lati.",
          [("c_rt1.jpg", "Partenza"), ("c_rt2.jpg", "Rotazione"), ("c_rt3.jpg", "Lato opposto")])],
 "RT2": [("Rotazione toracica, progressione: seduti a terra a gambe incrociate e poi a gambe estese.",
          [("c_rtp1.jpg", "Gambe incrociate"), ("c_rtp2.jpg", "Gambe estese")])],
 "ES6": [("Esercizio 6 – Allungamento degli estensori lombari: posizione di partenza e ginocchia portate al petto.",
          [("c_es1.jpg", "Partenza"), ("c_es2.jpg", "Ginocchia al petto")])],
 "DB": [("Livello 2, esercizio 1 – Dead bug: posizione di partenza ed estensione del braccio e della gamba opposti, alternando i lati.",
         [("c_db1.jpg", "Partenza"), ("c_db2.jpg", "Estensione"), ("c_db3.jpg", "Lato opposto")])],
 "SU1": [("Livello 2, esercizio 3 – Superman: posizione di partenza e sollevamento contemporaneo di braccia e gambe.",
          [("c_su1.jpg", "Partenza"), ("c_su2.jpg", "Superman")])],
 "SU2": [("Superman, versioni facilitate: sollevamento delle sole braccia o delle sole gambe.",
          [("c_su4.jpg", "Solo braccia"), ("c_su5.jpg", "Solo gambe")])],
 "SU3": [("Superman, versione 'swimming': braccio e gamba opposti si sollevano alternandosi.",
          [("c_su3.jpg", "Swimming")])],
 "PL1": [("Livello 2, esercizio 4 – Plank laterale: posizione di partenza e sollevamento del bacino.",
          [("c_pl1.jpg", "Partenza"), ("c_pl2.jpg", "Plank laterale")])],
 "PL2": [("Plank laterale, versione facilitata con le ginocchia appoggiate a terra.",
          [("c_pl3.jpg", "Sulle ginocchia")])],
 "PL3": [("Plank laterale, progressioni: sollevamento della gamba superiore e braccio verso il soffitto.",
          [("c_pl4.jpg", "Gamba sollevata"), ("c_pl5.jpg", "Braccio al soffitto")])],
 "WS": [("Livello 2, esercizio 5 – Wall sit: schiena appoggiata al muro, poi discesa fino a ginocchia a circa 90 gradi.",
         [("c_ws1.jpg", "Partenza"), ("c_ws2.jpg", "Wall sit")])],
 "CL1": [("Livello 2, esercizio 6 – Clamshell: posizione di partenza e apertura del ginocchio superiore.",
          [("c_cl1.jpg", "Partenza"), ("c_cl2.jpg", "Apertura")])],
 "CL2": [("Clamshell, progressione con elastico sopra le ginocchia.",
          [("c_cl3.jpg", "Partenza"), ("c_cl4.jpg", "Apertura")])],
 "ST1": [("Livello 3, esercizio 1 – Stacco rumeno: la sequenza di esecuzione.", "PANELS3", P("l3_stacco_", 5))],
 "ST2": [("Stacco, variante senza pesi: esercizio di mobilità per imparare l'hip hinge.", "PANELS2", P("l3_stacco_v", 4))],
 "SQ": [("Livello 3, esercizio 2 – Squat goblet: la sequenza di esecuzione.", "PANELS3", P("l3_squat_", 5)),
        ("Squat goblet: varianti con kettlebell e con uno zaino.", "PANELS2", P("l3_squat_v", 2))],
 "FA1": [("Livello 3, esercizio 3 – Farmer's carry: la sequenza di esecuzione.", "PANELS3", P("l3_farmer_", 5))],
 "FA2": [("Farmer's carry, variante bilaterale con un peso in ciascuna mano.", "PANELS3", P("l3_farmer_v", 3))],
 "STEP": [("Livello 3, esercizio 4 – Step up su rialzo: la sequenza di esecuzione.", "PANELS3", P("l3_step_", 5)),
          ("Step up: varianti e progressioni.", "PANELS3", P("l3_step_v", 3))],
 "PA": [("Livello 3, esercizio 5 – Pallof press: la sequenza di esecuzione.", "PANELS3", P("l3_pallof_", 5)),
        ("Pallof press, progressioni: elastico più resistente, maggiore distanza e posizione in mezzo inginocchiata.", "PANELS3", P("l3_pallof_v", 3))],
 "FOAM": [("Il foam roller: benefici principali e principi chiave.", "PANELS1", ["foam_top.jpg"]),
          ("Esempi di utilizzo del foam roller.", "PANELS3", P("foam_", 6))],
 "SCOLIOSI": [("Scoliosi funzionale e strutturale: il test di flessione in avanti (test di Adams).", "PANELS2", ["scol_f.jpg", "scol_s.jpg"]),
              "HTML:SCOLIOSI"],
 "SPONDILO": [("Il mal di schiena negli adolescenti: spondilolisi (a sinistra) e spondilite anchilosante giovanile (a destra).", "PANELS2", ["spon_l.jpg", "spon_a.jpg"]),
              "HTML:SPONDILO"],
}
HTMLBLOCKS = {
 "SCOLIOSI": """<div class="compare"><div class="col ok"><div class="box-label">Scoliosi funzionale (o antalgica)</div><ul>
<li>La gobba o la curva laterale scompaiono o si riducono in flessione.</li><li>Non è presente rotazione vertebrale significativa.</li>
<li>La deviazione cambia nel tempo e migliora con il trattamento.</li><li>È causata da dolore, spasmo muscolare o dismetria degli arti.</li></ul></div>
<div class="col ko"><div class="box-label">Scoliosi strutturale</div><ul>
<li>La gobba o la curva laterale persistono in flessione.</li><li>È presente rotazione vertebrale (gibbo costale).</li>
<li>La deviazione non cambia significativamente.</li><li>È dovuta a una deformità strutturale della colonna.</li></ul></div></div>
<aside class="keybox"><div class="box-label">Importante</div><p>Questo test è un’indicazione preliminare. Solo una valutazione medica specialistica con esame obiettivo e, se necessario, radiografie può confermare la diagnosi e il tipo di scoliosi.</p></aside>""",
 "SPONDILO": """<div class="compare"><div class="col ko"><div class="box-label">Spondilolisi: fattori di rischio</div><ul>
<li>Età: 10-18 anni.</li><li>Sport: ginnastica, nuoto a rana, tuffi, sollevamento pesi, danza.</li><li>Movimenti di iperestensione ripetuti della colonna lombare.</li></ul></div>
<div class="col ko"><div class="box-label">Spondilite: segni e sintomi</div><ul>
<li>Dolore lombare infiammatorio, peggiore al mattino e che migliora con il movimento.</li><li>Rigidità mattutina prolungata (oltre 30 minuti).</li>
<li>Dolore notturno che può svegliare.</li><li>Storia familiare di spondilite anchilosante.</li></ul></div></div>
<aside class="keybox"><div class="box-label">Quando consultare il medico</div><p>Dolore persistente oltre 2-4 settimane, dolore notturno, rigidità mattutina, dolore che limita le attività, perdita di peso, febbre o altri sintomi associati richiedono una valutazione medica.</p></aside>""",
}
AFTER = [
 ("L'allungamento degli estensori lombari è tra i più efficaci", "SED"),
 ("La rotazione lombosacrale in decubito", "ROT"),
 ("Il gatto-cammello è un esercizio classico", "GAT"),
 ("Lo stretching dello psoas è fondamentale", "FLE"),
 ("I muscoli ischio-crurali, quelli nella parte posteriore", "COS"),
 ("Per trovare la tua posizione neutra in posizione supina", "NEU"),
 ("Flessione in avanti:", "T1"), ("Estensione: sdraiati a pancia", "T2"), ("Rotazione: in quadrupedia", "T3"),
 ("Apertura dell'anca:", "T4"), ("Mobilità della caviglia:", "T5"),
 ("Quadrupedia bilanciata:", "FBD"), ("Ponte glutei: sdraiato", "FPG"), ("Squat: in piedi", "FSQ"),
 ("Come: sdraiati sulla schiena con le ginocchia piegate e i piedi appoggiati", "TR"),
 ("Come: dalla posizione supina con le ginocchia piegate", "PG"),
 ("Progressione: quando il ponte base è facile", "PGM"),
 ("Come: in quadrupedia, inizia dalla posizione neutra", "GC"),
 ("Come: dalla posizione di partenza del ponte base", "PGM"),
 ("Come: posizionati in quadrupedia, mani sotto le spalle", "BD1"),
 ("Errori comuni: ruotare il bacino verso il lato", "BD2"),
 ("Progressione: aggiungi un leggero movimento con la gamba estesa", "BD3"),
 ("Come: siediti su una sedia, piedi bene appoggiati", "RT1"),
 ("Progressione: esegui l'esercizio con la schiena completamente staccata", "RT2"),
 ("Come: sdraiato sulla schiena, porta entrambe le ginocchia al petto", "ES6"),
 ("Come: sdraiato sulla schiena, porta le braccia verso il soffitto", "DB"),
 ("Come: sdraiati a pancia in giù, braccia distese", "SU1"),
 ("Versione facilitata: solleva solo le braccia", "SU2"),
 ("Versione 'swimming'", "SU3"),
 ("Come: sdraiati su un fianco, appoggiato sul gomito", "PL1"),
 ("Versione facilitata: esegui il plank laterale", "PL2"),
 ("Progressione: aggiungi un sollevamento della gamba superiore", "PL3"),
 ("Come: appoggia la schiena al muro", "WS"),
 ("Come: sdraiati su un fianco, anche e ginocchia piegate", "CL1"),
 ("Progressione: aggiungi un elastico intorno alle cosce appena sopra", "CL2"),
 ("Come (stacco rumeno):", "ST1"), ("Versione senza pesi:", "ST2"),
 ("Come: tieni un peso (un kettlebell", "SQ"),
 ("Come: prendi un peso sostanzioso", "FA1"), ("Variante bilaterale:", "FA2"),
 ("Come: di fronte a un gradino", "STEP"),
 ("Come: hai bisogno di un elastico o di un cavo", "PA"),
]

# assign image keys in order
cnt = {}
for b in blocks:
    if b[0] == "IMG":
        pg = int(b[1].split(":")[0]); cnt[pg] = cnt.get(pg, 0) + 1
        b[1] = f"p{pg:02d}_{cnt[pg]}"

# ---------------------------------------------------------------- structural edits
out = []
i = 0
while i < len(blocks):
    tag, txt, pg = blocks[i]
    # case clinico Giulia: body was flagged red because of one coloured word
    if tag == "RED" and txt.startswith("Giulia"):
        out[-1][1] += " " + txt; i += 1; continue
    if tag == "RED":
        i += 1; continue
    if tag == "P" and txt.startswith("**Una** **postura**"):
        out.append(["BLUE", txt.replace("**", ""), pg]); i += 1; continue
    out.append([tag, txt, pg]); i += 1
blocks = out

def find(prefix):
    for k, b in enumerate(blocks):
        if b[1].startswith(prefix):
            return k
    raise KeyError(prefix)

# Ch.3: shorten the duplicated section on central sensitisation (explained in full in ch.4)
k = find("In chi soffre di dolore lombare cronico, si sviluppa spesso")
blocks[k][1] = ("In chi soffre di dolore lombare cronico si sviluppa spesso un fenomeno chiamato "
    "sensibilizzazione centrale: il sistema nervoso diventa iperattivo nel processare i segnali di dolore "
    "e ne abbassa la soglia, così che stimoli normalmente innocui, o appena fastidiosi, vengono percepiti "
    "come dolorosi. Il dolore tende a estendersi a zone che in origine non erano coinvolte e diventa "
    "sproporzionato rispetto allo stimolo. Per questo il trattamento non può limitarsi ai tessuti periferici, "
    "ma deve includere la modulazione del sistema nervoso: ne parleremo in dettaglio nel capitolo 4.")
del blocks[k + 1]

# Intro: no appendices exist in the book
k = find("Troverai nel testo diversi elementi grafici.")
blocks[k][1] = blocks[k][1].replace(
    "Le appendici alla fine raccolgono gli esercizi in formato scheda, il glossario e i riferimenti scientifici.",
    "Nel capitolo 8 gli esercizi sono presentati in forma di scheda, con serie, ripetizioni e illustrazioni passo per passo.")
k = find("Ho organizzato questo libro seguendo una logica progressiva")
blocks[k][1] = blocks[k][1].replace(
    "Gli ultimi affrontano la prevenzione a lungo termine e i casi in cui è necessario un supporto professionale.",
    "Gli ultimi propongono un programma pratico di allenamento e gli strumenti per mantenere i risultati nel tempo.")

# Ch.6 cervicalgia: avoid repeating the numbers already given in ch.3
k = find("Il dolore cervicale legato alla postura")
blocks[k][1] = blocks[k][1].replace(
    "Con la testa in posizione neutra, il peso che la colonna cervicale deve sostenere è di circa 5-6 kg. Con una flessione di 30 gradi in avanti, quel carico sale a circa 18 kg. A 60 gradi, supera i 27 kg.",
    "Come abbiamo visto nel capitolo 3, già a 30 gradi di flessione il carico sulla colonna cervicale si triplica rispetto alla posizione neutra, e a 60 gradi arriva a circa 27 kg.")

# Ch.8 test di mobilità: add the two tests illustrated by the author's photos
k = find("Rotazione: in quadrupedia, porta una mano")
blocks.insert(k + 1, ["P", "Apertura dell'anca: in affondo, con il ginocchio posteriore appoggiato a terra e le mani sui fianchi, porta il bacino in avanti mantenendo il busto eretto. Senti un allungamento nella parte anteriore dell'anca? È simile tra i due lati?", 75])
blocks.insert(k + 2, ["P", "Mobilità della caviglia: nella stessa posizione di affondo, porta il ginocchio anteriore in avanti, oltre la punta del piede, mantenendo il tallone ben appoggiato a terra. Il tallone si solleva presto? Il movimento è uguale a destra e a sinistra?", 75])

# move test-photo figure after the test descriptions
ki = [n for n, b in enumerate(blocks) if b[0] == "IMG" and b[1] == "p75_1"][0]
img = blocks.pop(ki)
k = find("Mobilità della caviglia:")
blocks.insert(k + 1, img)


# Ch.8 Esercizio 4: variant with rotation removed at the author's request
k = find("Variante: aggiungi una rotazione toracica.")
del blocks[k]
# Monopodal bridge: refer to figure of level 1
k = find("Errori comuni: cedimento laterale del bacino")
pass

# Farmer's carry: correct naming of the variants
k = find("Variante bilaterale (suitcase carry)")
blocks[k][1] = ("Variante bilaterale: porta un peso in ciascuna mano e cammina (è il farmer's carry nella sua forma classica; "
                "la versione con un solo peso è detta anche suitcase carry). È più semplice e meno impegnativa per i muscoli "
                "laterali del tronco, ma anche meno allenante in termini di stabilità.")

# --- revisione dell'autore (dicembre 2026)
k = find("La sedia e la postazione di lavoro"); blocks[k][1] = "L'importanza della sedia"
del blocks[find("Il monitor del computer dovrebbe essere posizionato")]
k = find("La temperatura, il caldo e il freddo"); blocks[k][0] = "H2"
k = find("Test di forza funzionale"); blocks[k][1] = "Test di forza di base"
k = find("Squat su una gamba:")
blocks[k][1] = ("Squat: in piedi, riesci a fare uno squat scendendo a 90° senza perdere la curva lombare, mantenendo "
                "le ginocchia in linea con le punte dei piedi? Lo squat test valuta non solo la forza degli arti inferiori "
                "e del medio gluteo, ma anche la stabilità dell'anca e della schiena.")
k = find("Errori comuni: alzare troppo la gamba (più del parallelo)")
blocks[k][1] = ("Errori comuni: ruotare il bacino verso il lato della gamba estesa, alzare troppo la gamba (più del parallelo) "
                "causando un'estensione lombare eccessiva, alzare la testa guardando in avanti. Immagina di tenere un "
                "bicchiere d'acqua sulla schiena: non deve cadere.")
k = find("(uno dei principali regolatori")
blocks[k - 1][1] += " " + blocks[k][1]; del blocks[k]

# Paragraph splits for run-on blocks
SPLITS = [
 " I segnali tipici della cervicalgia", " In molti casi questi sintomi", " La buona notizia è che la cervicalgia",
 " La gestione passa attraverso", " Il primo passo è l'osservazione.", " Il secondo passo è identificare",
 " Il terzo passo è lavorare", " Il quarto passo, quello che",
 " Sei arrivato alla fine di questo libro.", " Forse hai scoperto che", " Se è così, questo libro",
 " Hai capito che la colonna", " Hai scoperto che la diagnostica", " Hai avuto in mano un programma",
 " La seconda cosa è la pazienza.", " La terza cosa è non isolarti.",
 " In tutti questi anni di lavoro clinico", " Se non si pratica altro sport", " Sei una di quelle persone.", " La tua schiena è più forte",
]
nb = []
for b in blocks:
    if b[0] == "P":
        t = b[1]
        for s in SPLITS:
            t = t.replace(s, "¶" + s.strip())
        for part in t.split("¶"):
            nb.append(["P", part.strip(), b[2]])
    else:
        nb.append(b)
blocks = nb

# conclusion: the opening sentences go on the opener page, as in the introduction
k = find("La schiena non è il nemico. È la struttura")
blocks[k][0] = "LEAD"
# weekly schedules: one line per day
for b in blocks:
    if b[0] == "P" and b[1].startswith("Lunedì:"):
        b[0] = "DAYS"
# photos and panels right under the paragraph they illustrate
for prefix, key in AFTER:
    k = find(prefix)
    blocks.insert(k + 1, ["IMG", "after:" + key, blocks[k][2]])
    FIG["after:" + key] = key

# ---------------------------------------------------------------- HTML rendering
def esc(s):
    s = html.escape(s, quote=False)
    s = s.replace("'", "’")
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    # typographic quotes: ’word’ used as quotation marks -> ‘word’
    s = re.sub(r"(^|[\s(“])’", r"\1‘", s)
    s = s.replace(" - ", " – ")
    return s

LEADINS = ["Serie e ripetizioni", "Perché", "Come (stacco rumeno)", "Come", "Errori comuni", "Progressione",
           "Variante bilaterale", "Variante", "Versione facilitata", "Versione senza pesi", "Versione ‘swimming’",
           "Il punto chiave", "Applicazione pratica", "Flessione in avanti", "Estensione", "Rotazione",
           "Apertura dell’anca", "Mobilità della caviglia", "Ponte glutei", "Quadrupedia bilanciata",
           "Squat", "Ricerca chiave", "Dato chiave", "Test semplice per i glutei"]

def leadin(s):
    for l in LEADINS:
        if s.startswith(l + ":"):
            return f'<span class="lead-in">{l}:</span>' + s[len(l) + 1:]
    return s

chap = 0
figno = 0
secno = 0
toc = []
body = []
sec_id = 0
in_chapter = False
need_dropcap = False

def fig_html(src, cap, cls=""):
    global figno
    figno += 1
    lab = f"Figura {chap}.{figno}" if chap else f"Figura {figno}"
    return (f'<figure class="{cls}"><img src="fig/{src}" alt=""><figcaption>'
            f'<span class="fignum">{lab}</span>{esc(cap)}</figcaption></figure>')

def panels_html(cap, mode, files):
    global figno
    figno += 1
    lab = f"Figura {chap}.{figno}"
    cells = "".join(f'<div class="pn"><img src="fig/{f}" alt=""></div>' for f in files)
    return (f'<figure class="panels {mode.lower()}"><div class="grid">{cells}</div><figcaption>'
            f'<span class="fignum">{lab}</span>{esc(cap)}</figcaption></figure>')

def photo_html(cap, items):
    global figno
    figno += 1
    lab = f"Figura {chap}.{figno}"
    n = len(items)
    from PIL import Image as _I
    w, h = _I.open(os.path.join(W, "fig", items[0][0])).size
    land = " land" if w > h else ""
    cells = "".join(f'<div class="ph"><img src="fig/{s}" alt=""><span>{esc(t)}</span></div>' for s, t in items)
    return (f'<figure class="photos n{n}{land}"><div class="grid">{cells}</div><figcaption>'
            f'<span class="fignum">{lab}</span>{esc(cap)}</figcaption></figure>')

KEYLABELS = {"Dato chiave": "Dato chiave", "Ricerca chiave": "Ricerca chiave", "Test semplice per i glutei": "Prova anche tu"}

header_open = False
for tag, txt, pg in blocks:
    if header_open and tag != "LEAD":
        body.append("</header>"); header_open = False
    if tag == "H1":
        if in_chapter:
            body.append("</section>")
        m = re.match(r"Capitolo (\d+) — (.+)", txt)
        sec_id += 1
        sid = f"s{sec_id}"
        secno = 0
        if m:
            chap = int(m.group(1)); figno = 0
            title = m.group(2)
            body.append(f'<section class="chapter"><header class="opener"><div class="bignum">{chap:02d}</div>'
                        f'<div class="kicker">Capitolo {chap}</div><h1 id="{sid}">{esc(title)}</h1>')
            toc.append(("ch", f"{chap:02d}", title, sid))
        else:
            chap = 0 if txt == "Introduzione" else chap
            body.append(f'<section class="chapter unnumbered"><header class="opener"><div class="bignum"></div>'
                        f'<div class="kicker">{"Prima di iniziare" if txt == "Introduzione" else "Per concludere"}</div>'
                        f'<h1 id="{sid}">{esc(txt)}</h1>')
            toc.append(("ch", "", txt, sid))
        in_chapter = True
        need_dropcap = True
        header_open = True
        continue
    if tag == "LEAD":
        if txt.startswith("Una schiena sana non è assenza"):
            body.append(f'<div class="closing"><p>{esc(txt)}</p></div>')
        else:
            body.append(f'<p class="chapter-lead">{esc(txt)}</p>')
            if header_open:
                body.append("</header>"); header_open = False
        continue
    if tag == "H2":
        sec_id += 1; sid = f"s{sec_id}"
        numbered = chap > 0 and not (txt.startswith("Quello che hai") or txt.startswith("Cosa fare") or txt.startswith("Una parola finale"))
        lm = re.match(r"Livello (\d): (.+)", txt)
        if lm:
            secno += 1
            body.append(f'<h2 id="{sid}" class="level"><span class="lvl">Livello {lm.group(1)}</span>'
                        f'<span class="lvl-title">{esc(lm.group(2))}</span></h2>')
            toc.append(("h2", f"{chap}.{secno}", txt, sid))
            continue
        if numbered:
            secno += 1
            num = f"{chap}.{secno}"
            body.append(f'<h2 id="{sid}"><span class="secnum">{num}</span>{esc(txt)}</h2>')
            toc.append(("h2", num, txt, sid))
        else:
            body.append(f'<h2 id="{sid}">{esc(txt)}</h2>')
            toc.append(("h2", "", txt, sid))
        continue
    m = re.match(r"Esercizio (\d+): (.+?) Serie e ripetizioni: (.*)$", txt)
    if m:
        t = m.group(2).rstrip(". ")
        body.append(f'<div class="exercise"><div class="ex-head"><span class="ex-num">Esercizio {m.group(1)}</span>'
                    f'<span class="ex-title">{esc(t)}</span></div>'
                    f'<div class="ex-rx"><span class="rx-label">Serie e ripetizioni</span>{esc(m.group(3))}</div></div>')
        continue
    if tag == "H3":
        body.append(f"<h3>{esc(txt)}</h3>")
        continue
    if tag == "P":
        if txt.startswith("Durata consigliata"):
            d = txt.split(":", 1)
            body.append(f'<p class="duration"><span>{esc(d[0])}</span>{esc(d[1])}</p>'); continue
        if txt == "Dott. Gianluca Santambrogio":
            body.append(f'<p class="signature">Dr. Gianluca Santambrogio</p>'); continue
        h = leadin(esc(txt))
        if 'class="lead-in"' in h:
            cls = ' class="li"'
        else:
            cls = ""
            if need_dropcap:
                cls = ' class="dropcap"'
                m2 = re.match(r"([A-ZÈÀ])(’)?(\S*)(.*)$", h, re.S)
                if m2:
                    h = f'<span class="dc">{m2.group(1)}</span>{m2.group(2) or ""}{m2.group(3)}{m2.group(4)}'
                need_dropcap = False
        body.append(f"<p{cls}>{h}</p>")
        continue
    if tag == "DAYS":
        parts = re.split(r"(?:^|(?<=\.)\s)(Lunedì|Martedì|Mercoledì|Giovedì|Venerdì|Sabato|Domenica|Gli altri giorni):\s*", txt)
        items = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]
        lis = "".join(f'<li><span class="day">{d}</span>{esc(t)}</li>' for d, t in items)
        body.append(f'<ul class="days">{lis}</ul>')
        continue
    if tag in ("BLUE", "ITAL"):
        body.append(f'<blockquote class="pull"><p>{esc(txt)}</p></blockquote>')
        continue
    if tag == "GREEN":
        label = "Da ricordare"
        for k, v in KEYLABELS.items():
            if txt.startswith(k + ":"):
                label = v; txt = txt[len(k) + 1:].strip(); txt = txt[0].upper() + txt[1:]
        body.append(f'<aside class="keybox"><div class="box-label">{label}</div><p>{esc(txt)}</p></aside>')
        continue
    if tag == "GREY":
        m = re.match(r"CASO CLINICO — (.+?\d+ anni, [^A-Z]+?)(?: ([A-Z].*))?$", txt)
        who, story = m.group(1).strip(), (m.group(2) or "")
        name, rest = who.split(",", 1)
        body.append(f'<aside class="case"><div class="box-label">Caso clinico</div>'
                    f'<div class="case-who"><strong>{esc(name)}</strong>,{esc(rest)}</div><p>{esc(story)}</p></aside>')
        continue
    if tag == "IMG":
        f = FIG[txt]
        if f is None:
            continue
        if isinstance(f, str):
            for entry in PHOTOS[f]:
                if isinstance(entry, str) and entry.startswith("HTML:"):
                    body.append(HTMLBLOCKS[entry[5:]])
                elif len(entry) == 3:
                    body.append(panels_html(*entry))
                else:
                    body.append(photo_html(*entry))
            continue
        if isinstance(f, list):
            for x in f:
                body.append(fig_html(x[0], x[1], x[2] if len(x) > 2 else ""))
            continue
        body.append(fig_html(f[0], f[1], f[2] if len(f) > 2 else ""))
        continue
    print("UNHANDLED", tag, txt[:60])
body.append("</section>")

toc_html = []
for kind, num, title, sid in toc:
    if kind == "ch":
        lab = f'<span class="tnum">{num}</span>' if num else '<span class="tnum"></span>'
        toc_html.append(f'<li class="toc-ch"><a href="#{sid}">{lab}<span class="tt">{esc(title)}</span></a></li>')
    else:
        lab = f'<span class="snum">{num}</span>' if num else '<span class="snum"></span>'
        toc_html.append(f'<li class="toc-h2"><a href="#{sid}">{lab}<span class="tt">{esc(title)}</span></a></li>')

tpl = open(os.path.join(W, "template.html")).read()
doc = tpl.replace("{{TOC}}", "\n".join(toc_html)).replace("{{BODY}}", "\n".join(body))
open(os.path.join(W, "libro.html"), "w").write(doc)
print("chapters/sections:", len(toc), "figures written")

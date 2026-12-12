"""Giro 2026-12-12, blocco 2 – Biochimica II, pagine e argomenti meno coperti: glicolisi aerobia e
anaerobia (p. 48), ossalacetato (p. 75), β-ossidazione (pp. 182–188), corpi chetonici e
integrazione notturna (p. 192), biosintesi degli acidi grassi (pp. 194–198), esteri del colesterolo
e ipercolesterolemia familiare (pp. 220–223), statine (pp. 224–225), digestione delle proteine
(pp. 226–231), proteasoma (pp. 233–236), chiralità degli amminoacidi (pp. 241–242), ciclo
dell'urea e destino dell'ammoniaca (pp. 246–253), folato, metionina e anemie (pp. 265–272), vie
specializzate e glicina (pp. 273–277), Ca²⁺ mitocondriale (p. 298), recettori steroidei (p. 300),
ossido nitrico (p. 306)."""
from bank_common import q as _q

BI, BII, BM = "Biochimica I", "Biochimica II", "Biologia molecolare"


def q(*a, src=BII, **k):
    _q(*a, src=src, **k)


# ── Glicolisi e ciclo di Krebs (pp. 48, 75) ──────────────────────────────
q("u1212-101", "m2-glicolisi", "m", "48", "Che cosa distingue la glicolisi «aerobia» da quella «anaerobia»?", [
  "Il destino del piruvato: ossidato nel mitocondrio con O₂, oppure fermentato senza",
  "Le reazioni: senza O₂ la glicolisi usa enzimi diversi e una sequenza diversa",
  "La sede: quella aerobia avviene nel mitocondrio, quella anaerobia nel citosol",
  "Il consumo di O₂: la GAP deidrogenasi aerobia usa direttamente l'ossigeno",
  "Il prodotto: quella aerobia forma piruvato, quella anaerobia direttamente acetil-CoA",
  ], 0,
  "La glicolisi non usa ossigeno: le dieci reazioni sono le stesse, sempre nel citosol. L'ossigeno decide il destino del piruvato: con O₂ entra nel mitocondrio (Krebs e fosforilazione ossidativa), senza O₂ viene ridotto a lattato per rigenerare il NAD⁺.")

q("u1212-102", "m3-krebs", "f", "75", "Che tipo di molecola è l'ossalacetato, con cui comincia il ciclo di Krebs?", [
  "Un α-chetoacido monocarbossilico a 3 atomi di carbonio",
  "Un α-chetoacido dicarbossilico a 4 atomi di carbonio",
  "Un idrossiacido tricarbossilico a 6 atomi di carbonio",
  "Un acido dicarbossilico insaturo a 4 atomi di carbonio",
  "Un α-chetoacido dicarbossilico a 5 atomi di carbonio",
  ], 1,
  "L'ossalacetato ha due carbossili e un gruppo chetonico in α (4 C). Il piruvato è un α-chetoacido a 3 C, il citrato un acido tricarbossilico a 6 C, il fumarato un dicarbossilico insaturo, l'α-chetoglutarato un α-chetoacido a 5 C.")

# ── β-ossidazione (pp. 182–188) ─────────────────────────────────────────
C = "m7-betaox"

q("u1212-104", C, "m", "184", "Perché, secondo la sbobina, la MCAD è una delle isoforme più importanti dell'acil-CoA deidrogenasi?", [
  "Perché è l'unica isoforma presente nei perossisomi e non nei mitocondri",
  "Perché ossida gli acidi grassi a catena molto lunga di origine vegetale",
  "Perché è l'unica isoforma che usa il NAD⁺ al posto del FAD legato",
  "Perché catalizza anche la tiolisi finale che libera l'acetil-CoA",
  "Perché gli acidi grassi a catena media si assorbono senza chilomicroni",
  ], 4,
  "L'acil-CoA deidrogenasi esiste in isoforme L, M e S per catene di lunghezza diversa. Gli acidi grassi a catena media sono molto disponibili perché vengono assorbiti quasi direttamente, senza chilomicroni; l'importanza della MCAD si vede dalle sue mutazioni. Le catene molto lunghe vanno nei perossisomi e tutte le isoforme usano FAD.")

q("u1212-105", C, "l", "185", "Nel deficit di MCAD (acil-CoA deidrogenasi a catena media), quale acido grasso la sbobina indica come elevato nel sangue?", [
  "Acido palmitico (C16)",
  "Acido ottanoico (C8)",
  "Acido butirrico (C4)",
  "Acido arachidonico (C20)",
  "Acido stearico (C18)",
  ], 1,
  "La MCAD lavora sui substrati a catena media: nel deficit (recessivo, si manifesta in omozigosi) si accumulano acidi grassi C8 come l'ottanoico, con steatosi, ipoglicemia, sonnolenza, vomito e coma.")

q("u1212-106", C, "f", "186", "Che cosa intende la sbobina per «acqua metabolica»?", [
  "L'acqua consumata dall'enoil-CoA idratasi a ogni singolo giro di β-ossidazione",
  "L'acqua che entra nei lisosomi per idrolizzare i trigliceridi di riserva",
  "L'acqua prodotta ossidando gli acidi grassi, sfruttata ad es. dal dromedario",
  "L'acqua liberata dalla lipoproteina lipasi quando scinde i trigliceridi",
  "L'acqua legata al glicogeno, che si libera quando il glicogeno viene degradato",
  ], 2,
  "L'ossidazione completa degli acidi grassi produce molta acqua (gli elettroni di NADH e FADH₂ riducono l'O₂ ad H₂O); cammello e dromedario usano i grassi della gobba anche come fonte d'acqua. L'idratasi e le lipasi consumano acqua, non la producono.")

q("u1212-107", C, "l", "186–187", "Per ossidare un acido grasso con due doppi legami (ad esempio il linoleoil-CoA), quale enzima serve oltre all'isomerasi, e con quale coenzima?", [
  "La 2,4-dienoil-CoA reduttasi, che usa NADPH",
  "La 2,4-dienoil-CoA ossidasi, che usa il FAD",
  "L'enoil-CoA idratasi perossisomiale, senza coenzimi",
  "La metilmalonil-CoA mutasi, che usa la vitamina B12",
  "La Δ⁹-desaturasi del reticolo, che usa il NADH",
  ], 0,
  "Per gli insaturi serve la cis-Δ³-enoil-CoA isomerasi; per i polinsaturi anche la 2,4-dienoil-CoA reduttasi, NADPH-dipendente. La mutasi a B12 serve per gli acidi grassi a numero dispari di carboni; la desaturasi è un enzima della sintesi.",
  note="Sbobina di Biochimica II, p. 186: c'è scritto che i due enzimi aggiuntivi servono «per degradare gli acidi grassi saturi e insaturi»; la versione corretta è che servono solo per gli insaturi (l'isomerasi per i monoinsaturi, isomerasi e reduttasi per i polinsaturi) (Lehninger).")

q("u1212-108", C, "a", "188", "Rispetto a un giro di β-ossidazione mitocondriale, un giro nel perossisoma rende circa 1,5 ATP in meno. Perché?", [
  "Perché nel perossisoma il NADH non si forma e manca la terza reazione del giro",
  "Perché l'acetil-CoA perossisomiale viene ossidato a CO₂ direttamente dalla catalasi",
  "Perché l'attivazione dell'acido grasso nel perossisoma costa un ATP in più a ogni giro",
  "Perché il FADH₂ dell'acil-CoA ossidasi cede gli elettroni direttamente all'O₂",
  "Perché la tiolasi perossisomiale libera propionil-CoA invece di acetil-CoA",
  ], 3,
  "L'acil-CoA ossidasi perossisomiale riossida il FADH₂ direttamente con l'O₂ e forma H₂O₂, poi scissa dalla catalasi: quegli elettroni non arrivano al coenzima Q, quindi si perdono gli 1,5 ATP del FAD.")

# ── Corpi chetonici e integrazione notturna (p. 192) ─────────────────────
q("u1212-109", "m7-chetoni", "h", "192", "Di notte, a digiuno, più organi collaborano per rifornire il cervello. Quale schema è coerente con la sbobina?", [
  "Insulina dal pancreas, glucosio dal glicogeno muscolare; il fegato fa i corpi chetonici e li ossida",
  "L'adipe fa corpi chetonici, il fegato li ossida, il muscolo cede alanina e lattato al cervello",
  "Glucagone, amminoacidi dal muscolo, acidi grassi dall'adipe; il fegato fa glucosio e corpi chetonici",
  "Il muscolo fa corpi chetonici dagli amminoacidi, il fegato li esporta con le VLDL al cervello",
  "L'adipe cede glicerolo e acidi grassi direttamente al cervello, che li ossida come fonte principale di energia",
  ], 2,
  "Il glucagone mobilizza i grassi; il muscolo fornisce amminoacidi per la gluconeogenesi e l'adipe acidi grassi, che nel fegato (β-ossidazione nella zona periportale) danno acetil-CoA per i corpi chetonici. Glucosio e corpi chetonici vanno al cervello. Il muscolo non libera glucosio e solo il fegato fa corpi chetonici.")

# ── Biosintesi degli acidi grassi (pp. 194–198) ──────────────────────────
C = "m7-biosintesi"

q("u1212-110", C, "m", "194", "Dopo un pasto il citrato si accumula nel mitocondrio epatico ed esce nel citosol. Quali enzimi del ciclo di Krebs, inibiti, lo fanno accumulare?", [
  "Citrato sintasi e succinato deidrogenasi, inibite dal glucagone tramite la PKA",
  "Isocitrato deidrogenasi e α-chetoglutarato deidrogenasi, inibite da ATP e NADH",
  "Aconitasi e fumarato idratasi, inibite dall'acetil-CoA e dal malonil-CoA citosolico",
  "Malato deidrogenasi e citrato sintasi, inibite dall'ADP e dall'AMP quando sono alti",
  "Succinil-CoA sintetasi e aconitasi, inibite dal NAD⁺ e dal Ca²⁺ alti",
  ], 1,
  "Con ATP e NADH alti si fermano isocitrato deidrogenasi e α-chetoglutarato deidrogenasi: l'isocitrato torna citrato, che si accumula ed esce con il trasportatore del citrato, fonte di acetil-CoA per la sintesi degli acidi grassi.")

q("u1212-111", C, "h", "194–195", "L'ATP-citrato liasi libera nel citosol acetil-CoA e ossalacetato. Che fine fa l'ossalacetato, e che vantaggio dà alla sintesi degli acidi grassi?", [
  "Rientra intatto nel mitocondrio con un suo trasportatore e rigenera subito il citrato",
  "Viene trasformato in PEP dalla PEP carbossichinasi e va nella gluconeogenesi",
  "Diventa malato, poi piruvato con l'enzima malico che forma NADPH; il piruvato rientra",
  "Viene transaminato ad aspartato, che dona il secondo azoto al ciclo dell'urea",
  "Viene ossidato dal complesso I, che produce l'ATP per l'acetil-CoA carbossilasi",
  ], 2,
  "La malato deidrogenasi citosolica lo riduce a malato; l'enzima malico decarbossila ossidativamente il malato a piruvato producendo NADPH, che serve alla sintesi. Il piruvato rientra nel mitocondrio e la piruvato carbossilasi riforma l'ossalacetato, che non ha un trasportatore mitocondriale proprio.")

q("u1212-112", C, "l", "195", "Quali sono le tre reazioni dipendenti dalla biotina citate nella sbobina?", [
  "Piruvato deidrogenasi, α-chetoglutarato deidrogenasi, transchetolasi",
  "Piruvato carbossilasi, PEP carbossichinasi, metilmalonil-CoA mutasi",
  "Acetil-CoA carbossilasi, HMG-CoA reduttasi, carbamil fosfato sintetasi I",
  "Propionil-CoA carbossilasi, glutammato deidrogenasi, enzima malico",
  "Piruvato, propionil-CoA e acetil-CoA carbossilasi",
  ], 4,
  "Sono tutte carbossilazioni ATP-dipendenti che usano bicarbonato e il braccio mobile della biotina. PDH, α-chetoglutarato DH e transchetolasi usano la TPP; la mutasi usa la B12; la PEP carbossichinasi usa GTP ma non biotina.",
  note="Sbobina di Biochimica II, p. 195: c'è scritto che l'acetil-CoA «subisce una decarbossilazione per formare il malonil-CoA»; la versione corretta è una carbossilazione, perché si aggiunge un carbossile dal bicarbonato (Lehninger).")

q("u1212-113", C, "a", "197", "L'acetil-CoA carbossilasi è stata fosforilata dopo uno stimolo del glucagone. Che cosa succede se nel citosol aumenta molto il citrato?", [
  "Il citrato riporta in parte l'enzima fosforilato verso la forma attiva",
  "Il citrato defosforila l'enzima legandosi al sito della fosfatasi 2A",
  "Nulla: l'enzima fosforilato è insensibile a qualsiasi effettore allosterico",
  "Il citrato lo inibisce di più, perché favorisce i protomeri inattivi",
  "Il citrato viene carbossilato al posto dell'acetil-CoA e forma malonato",
  ], 0,
  "La fosforilazione inibisce l'enzima, ma alte concentrazioni di citrato (effettore allosterico positivo, che favorisce la forma polimerica) lo rendono parzialmente attivo; sull'enzima defosforilato basta pochissimo citrato. Il citrato non ha attività fosfatasica.")

q("u1212-114", C, "m", "197–198", "Com'è organizzato l'acido grasso sintasi dei mammiferi e quale vantaggio dà questa struttura?", [
  "Sette enzimi separati nel citosol, che lavorano da soli e si regolano ciascuno per conto proprio",
  "Un piccolo monomero nella matrice mitocondriale, che lavora accanto agli enzimi del Krebs",
  "Un complesso fissato alla membrana del reticolo, che lavora insieme al citocromo b5",
  "Un dimero di grandi polipeptidi a tre domini: ogni prodotto è subito substrato del successivo",
  "Un tetramero con quattro siti uguali, che sintetizzano insieme quattro acidi grassi diversi",
  ], 3,
  "È un dimero di polipeptidi (circa 250 kDa ciascuno secondo la sbobina), ognuno con tre domini; il braccio di fosfopanteteina dell'ACP sposta l'intermedio da un sito all'altro, così il prodotto di una reazione è subito disponibile per la successiva. Il prodotto è uno solo, a 16 atomi di carbonio.")

q("u1212-115", C, "h", "194–197", "Dopo un pasto ricco, il citrato esce dal mitocondrio epatico. Quale insieme di effetti ha nel citosol?", [
  "Dà acetil-CoA (ATP-citrato liasi), attiva l'acetil-CoA carbossilasi e frena la PFK1",
  "Dà acetil-CoA (ATP-citrato liasi), inibisce l'acetil-CoA carbossilasi e attiva la PFK1",
  "Dà ossalacetato per la gluconeogenesi, attiva la PEPCK e frena la piruvato chinasi",
  "Attiva la carnitina aciltrasferasi I, avvia la β-ossidazione e frena la lipogenesi",
  "Inibisce l'ATP-citrato liasi, attiva la glicogeno fosforilasi e frena la PFK2",
  ], 0,
  "Il citrato citosolico è sia la fonte di acetil-CoA sia l'attivatore allosterico dell'acetil-CoA carbossilasi (favorisce la forma polimerica); inibendo la PFK1 segnala che l'energia è abbondante. Il malonil-CoA prodotto blocca la carnitina aciltrasferasi I, quindi la β-ossidazione.")

# ── Lipoproteine e colesterolo (pp. 220–225) ─────────────────────────────
q("u1212-116", "m7-lipoproteine", "a", "218, 220", "Gli esteri del colesterolo si formano sia nelle cellule (ACAT) sia nelle HDL (LCAT). Che cosa distingue le due reazioni?", [
  "L'ACAT usa la fosfatidilcolina e libera lisolecitina; la LCAT usa l'acil-CoA",
  "Entrambe usano l'acil-CoA, ma la LCAT lavora solo all'interno degli epatociti",
  "L'ACAT usa l'acil-CoA; la LCAT prende l'acido grasso in posizione 2 della lecitina",
  "L'ACAT idrolizza gli esteri e la LCAT li forma: hanno azioni opposte",
  "La LCAT usa i trigliceridi delle VLDL; l'ACAT gli acidi grassi legati all'albumina",
  ], 2,
  "Nella cellula l'ACAT trasferisce un acile dall'acil-CoA all'OH del colesterolo. Sulla superficie delle HDL la LCAT trasferisce l'acido grasso in posizione 2 della fosfatidilcolina (lecitina) e libera lisolecitina.")

q("u1212-117", "m7-lipoproteine", "h", "222–223", "Un bambino ha colesterolo totale intorno a 680 mg/dl; entrambi i genitori sono intorno a 300 mg/dl. Quale interpretazione è coerente con la sbobina?", [
  "Malattia di Tangier: manca ABCA1 e il colesterolo non esce dalle cellule",
  "Ipercolesterolemia familiare omozigote: mancano recettori LDL funzionanti",
  "Deficit di lipoproteina lipasi: chilomicroni e VLDL non si svuotano",
  "Eccesso di colesterolo alimentare: la dieta della famiglia ne è troppo ricca",
  "Deficit di LCAT: le HDL non esterificano il colesterolo dei tessuti",
  ], 1,
  "Nell'ipercolesterolemia familiare gli omozigoti arrivano a circa 680 mg/dl e gli eterozigoti (qui i genitori) a circa 300; le LDL restano in circolo perché mancano recettori funzionanti. Il colesterolo alimentare pesa solo per circa il 10%; il deficit di lipoproteina lipasi dà soprattutto ipertrigliceridemia; nella malattia di Tangier il colesterolo non esce dalle cellule verso le HDL.")

C = "m7-colesterolo"

q("u1212-118", C, "f", "224", "Quale effetto collaterale delle statine ricorda la sbobina, per cui vanno controllati i dolori muscolari?", [
  "Rabdomiolisi, con rilascio di mioglobina nel sangue",
  "Ipoglicemia grave, per blocco della gluconeogenesi",
  "Emolisi, per mancanza di colesterolo nelle membrane",
  "Steatorrea, perché calano i sali biliari nell'intestino",
  "Iperammoniemia, per inibizione del ciclo dell'urea",
  ], 0,
  "Le statine inibiscono competitivamente la HMG-CoA reduttasi; un effetto drastico sulla produzione di colesterolo endogeno può causare danno muscolare fino alla rabdomiolisi, con mioglobina nel sangue.")

q("u1212-119", C, "m", "224–225", "Perché gli integratori di riso rosso fermentato possono abbassare il colesterolo, secondo la sbobina?", [
  "Contengono steroli vegetali che competono con il colesterolo per l'assorbimento",
  "Contengono fibre che legano i sali biliari e ne aumentano l'escrezione con le feci",
  "Contengono acidi grassi ω-3 che riducono la sintesi epatica delle VLDL",
  "Contengono statine naturali, prodotte dal fungo che fa la fermentazione",
  "Contengono un inibitore del trasportatore NPC1L1, simile all'ezetimibe",
  ], 3,
  "Le statine sono state scoperte tra le molecole prodotte dai funghi; il riso fermentato da un fungo contiene statine naturali (la monacolina K, identica alla lovastatina: non è nelle sbobine). Gli steroli vegetali (es. Danacol) agiscono invece competendo con il colesterolo per l'assorbimento.")

# ── Digestione delle proteine (pp. 226–231) ──────────────────────────────
C = "m8-digestione"

q("u1212-120", C, "h", "226", "In una pancreatite acuta, ad esempio per ostruzione del dotto pancreatico, il tessuto pancreatico viene distrutto. Quale meccanismo è coerente con la sbobina?", [
  "Gli zimogeni si attivano nel pancreas e le proteasi digeriscono il tessuto",
  "L'acido gastrico risale nel dotto e denatura le proteine delle cellule acinose",
  "I sali biliari ristagnano e sciolgono le membrane delle cellule pancreatiche",
  "La lipoproteina lipasi pancreatica idrolizza i fosfolipidi delle membrane cellulari",
  "Manca l'insulina e le cellule acinose muoiono per mancanza di glucosio",
  ], 0,
  "Le proteasi pancreatiche sono prodotte come zimogeni e tenute a bada da inibitori proprio per evitare l'autodigestione: se si attivano nel pancreas invece che nell'intestino, distruggono il tessuto che le produce.")

q("u1212-121", C, "f", "227", "Dopo quali residui taglia la tripsina, secondo la sbobina?", [
  "Dopo gli amminoacidi aromatici e idrofobici",
  "Dopo i residui di prolina e di glicina",
  "Dopo i residui di aspartato e glutammato",
  "Dopo i residui di cisteina e metionina",
  "Dopo i residui di lisina e arginina",
  ], 4,
  "La tripsina riconosce le catene laterali basiche di lisina e arginina; la chimotripsina preferisce gli amminoacidi idrofobici (aromatici).")

q("u1212-122", C, "m", "227, 231", "Quale affermazione su endopeptidasi ed esopeptidasi nella digestione delle proteine è corretta?", [
  "Le endopeptidasi tagliano alle estremità della catena, le esopeptidasi all'interno",
  "Tripsina e chimotripsina tagliano dentro la catena; poi agiscono amminopeptidasi",
  "Le esopeptidasi lavorano solo nello stomaco, perché hanno bisogno di un pH vicino a 2",
  "Le endopeptidasi liberano subito amminoacidi singoli, senza formare oligopeptidi",
  "Tutte le proteasi digestive sono esopeptidasi a serina, attivate dai sali biliari",
  ], 1,
  "Tripsina e chimotripsina sono endopeptidasi (tagliano al centro della catena); gli oligopeptidi rimasti sono demoliti da amminopeptidasi di membrana dell'orletto a spazzola, e gli amminoacidi passano nel sangue.")

q("u1212-123", C, "a", "231", "La sbobina scrive che la colecistochinina (CCK) «favorisce il nuovo pH dell'intestino». Qual è il suo ruolo secondo i testi di riferimento?", [
  "Stimola il bicarbonato pancreatico, che neutralizza il chimo acido",
  "Stimola le cellule parietali a produrre più acido cloridrico",
  "Fa secernere gli enzimi pancreatici e contrarre la colecisti",
  "Inibisce la secrezione di pepsinogeno da parte delle cellule principali",
  "Stimola la fame agendo sul nucleo arcuato dell'ipotalamo",
  ], 2,
  "La CCK, liberata dal duodeno quando arrivano grassi e amminoacidi, fa secernere gli zimogeni pancreatici e contrarre la colecisti. Il bicarbonato è stimolato dalla secretina; la fame dalla grelina.",
  note="Sbobina di Biochimica II, p. 231: c'è scritto che la colecistochinina «favorisce il nuovo pH dell'intestino»; la versione corretta è che la CCK stimola la secrezione degli enzimi pancreatici e la contrazione della colecisti, mentre il bicarbonato che neutralizza il chimo è stimolato dalla secretina (Lehninger).")

# ── Degradazione intracellulare delle proteine (pp. 233–236) ─────────────
C = "m8-lisosomi"

q("u1212-124", C, "m", "233", "Che cosa fanno le sequenze PEST in una proteina?", [
  "La indirizzano al reticolo endoplasmatico per la glicosilazione",
  "La stabilizzano, allungandone molto l'emivita nel citosol",
  "Fanno da segnale di importazione nella matrice mitocondriale",
  "La destabilizzano, favorendone una degradazione rapida",
  "Legano il piridossal fosfato e ne fanno un enzima a PLP",
  ], 3,
  "Le sequenze PEST (ricche di prolina, glutammato, serina e treonina: non è nelle sbobine) sono segnali destabilizzanti che accorciano l'emivita, come alcuni residui N-terminali secondo la regola dell'N-terminale.")

q("u1212-125", C, "l", "234", "Che tipo di legame unisce tra loro le ubiquitine della catena che porta una proteina al proteasoma?", [
  "Un tioestere tra una cisteina dell'E2 e la glicina C-terminale dell'ubiquitina",
  "Un legame peptidico classico tra gruppi α-amminici e α-carbossilici",
  "Un ponte disolfuro tra due cisteine di ubiquitine vicine nella catena",
  "Un legame fosfoestere tra una serina e il fosfato γ dell'ATP consumato",
  "Un isopeptidico tra la glicina C-terminale e l'ε-amminico della lisina 48",
  ], 4,
  "Il carbossile della glicina C-terminale di un'ubiquitina si lega al gruppo ε-amminico della Lys48 della successiva (legame isopeptidico, non sull'α-amminico); il segnale di degradazione è una catena di almeno 4 ubiquitine. Il tioestere è il legame dell'ubiquitina con E1 ed E2.")

q("u1212-126", C, "f", "236", "Quale ipotesi riporta la sbobina sul legame tra proteasoma e malattie neurodegenerative?", [
  "Un eccesso di attività del proteasoma distrugge i neurotrasmettitori",
  "Il proteasoma produce i peptidi amiloidi a partire dall'ubiquitina",
  "Un proteasoma poco efficiente favorirebbe l'accumulo di proteine",
  "La mancanza di lisosomi nei neuroni maturi impedisce del tutto l'autofagia",
  "Il proteasoma presenta antigeni neuronali e scatena l'autoimmunità",
  ], 2,
  "Alzheimer, Parkinson e corea di Huntington sono caratterizzati da accumuli di proteine; una ridotta funzione del proteasoma potrebbe contribuire, ma è ancora un'ipotesi.",
  note="Sbobina di Biochimica II, p. 236: c'è scritto che in queste malattie gli accumuli proteici sono «nell'ambiente extracellulare»; vale per le placche di amiloide dell'Alzheimer, ma nel Parkinson (corpi di Lewy) e nella corea di Huntington gli aggregati sono intracellulari (Lehninger).")

# ── Chiralità degli amminoacidi (pp. 241–242) ────────────────────────────
C = "m8-transaminazione"

q("u1212-127", C, "f", "241", "Che cosa ottenne Miller dalla miscela di gas che simulava l'atmosfera primordiale, e quale problema pose?", [
  "Amminoacidi racemici, mentre le proteine usano solo L-amminoacidi",
  "Solo L-amminoacidi, ma nessuno zucchero né alcuna base azotata nella miscela",
  "Proteine già ripiegate, ma del tutto prive di attività enzimatica",
  "Solo D-amminoacidi, cioè l'enantiomero opposto a quello delle proteine attuali",
  "Acidi nucleici a doppia elica, ma con zuccheri della serie L",
  ], 0,
  "Nell'esperimento di Miller (H₂, CH₄, NH₃, H₂O e scariche elettriche) si formarono amminoacidi in miscela racemica; non si sa ancora come si sia passati a una sola serie, L per gli amminoacidi e D per gli zuccheri.")

q("u1212-128", C, "m", "242", "Dove entriamo in contatto, secondo la sbobina, con amminoacidi della serie D?", [
  "Nelle proteine del latte materno, che contengono D-amminoacidi essenziali",
  "Negli ormoni peptidici dell'ipofisi, che sono tutti in serie D",
  "Nel collagene, dove la D-idrossiprolina stabilizza la tripla elica",
  "Nella parete batterica, dove catene di alanina uniscono gli zuccheri",
  "Nelle transaminasi epatiche, che lavorano solo su D-amminoacidi",
  ], 3,
  "Il peptidoglicano batterico contiene D-alanina; i D-amminoacidi vengono ossidati da un sistema diverso da quello degli L (D-amminoacido ossidasi: non è nelle sbobine). Le transaminasi sono specifiche per gli L-amminoacidi.")

# ── Ciclo dell'urea e destino dell'ammoniaca (pp. 246–253) ───────────────
C = "m8-urea"

q("u1212-129", C, "f", "246", "Come si classificano gli animali in base a come eliminano l'azoto?", [
  "Pesci ureotelici, uccelli ammoniotelici, uomo uricotelico",
  "Pesci ammoniotelici, uomo ureotelico, uccelli uricotelici",
  "Pesci uricotelici, uomo ammoniotelico, uccelli ureotelici",
  "Uomo e uccelli ureotelici, pesci uricotelici, rettili ammoniotelici",
  "Tutti i vertebrati ureotelici, solo gli invertebrati ammoniotelici",
  ], 1,
  "I pesci eliminano l'ammoniaca diluita nell'acqua; l'uomo la trasforma in urea, solubile; gli uccelli eliminano acido urico. Anche l'uomo forma acido urico dalle purine, ma è poco solubile e in eccesso dà la gotta.")

q("u1212-130", C, "l", "247", "In quale ordine si formano gli intermedi della reazione della carbamil fosfato sintetasi I?", [
  "Carbammato → carbossilfosfato → carbamil fosfato",
  "Carbamil-AMP → carbammato → carbamil fosfato",
  "Carbossilfosfato → carbammato → carbamil fosfato",
  "Citrullil-AMP → carbossilfosfato → carbamil fosfato",
  "Carbossibiotina → carbammato → carbamil fosfato",
  ], 2,
  "Il primo ATP fosforila il bicarbonato (carbossilfosfato); l'ammoniaca sostituisce il fosfato (carbammato, l'«acido carbammico»); il secondo ATP fosforila il carbammato. Il citrullil-AMP è invece l'intermedio dell'argininosuccinato sintetasi.")

q("u1212-131", C, "a", "247", "Dopo un pasto molto ricco di proteine, come si adatta l'organicazione dell'ammoniaca nel fegato?", [
  "L'arginina attiva la sintesi di N-acetilglutammato, che attiva la CPS I",
  "Il glutammato inibisce la CPS I, finché la glutammina sintetasi non lo smaltisce",
  "L'insulina fosforila la CPS I tramite la protein chinasi A e la rende attiva",
  "L'urea in eccesso attiva l'arginasi, che a sua volta stimola la CPS I",
  "L'ammoniaca in eccesso attiva direttamente l'ornitina transcarbamilasi nel citosol",
  ], 0,
  "La CPS I è attivata allostericamente dall'N-acetilglutammato (da glutammato + acetil-CoA); l'N-acetilglutammato sintasi è a sua volta attivata dall'arginina, che aumenta quando arrivano molti amminoacidi. L'ornitina transcarbamilasi è mitocondriale.")

q("u1212-132", C, "h", "250", "Un atleta passa da 0,8 a 1,6 g/kg di proteine al giorno e vuole sapere se le proteine in più diventano muscolo. Quale misura propone la sbobina e come si interpreta?", [
  "L'ammoniemia: se sale, le proteine in più vengono usate per la sintesi proteica",
  "La creatinina plasmatica: se cala, le proteine in più si depositano nel muscolo",
  "L'azotemia a digiuno: se scende, gli amminoacidi in più vengono ossidati nel fegato",
  "L'acido urico nelle urine delle 24 ore: se aumenta, significa che cresce la massa muscolare",
  "L'urea urinaria delle 24 ore: se sale in proporzione, gli amminoacidi extra sono degradati",
  ], 4,
  "Ogni amminoacido degradato, per energia o per fare grassi, lascia il suo azoto nell'urea: l'urea urinaria delle 24 ore indica quanti amminoacidi sono stati catabolizzati. Se aumenta in proporzione all'apporto, le proteine in più non diventano massa muscolare.")

q("u1212-133", C, "a", "250–251", "Quale di questi rischi di un eccesso cronico di proteine (soprattutto animali) NON è tra quelli indicati dalla sbobina?", [
  "Perdita di calcio dalle ossa, fino all'osteoporosi",
  "Aumento di IGF-1, che può favorire la crescita tumorale",
  "Affaticamento renale per la maggiore quantità di urea da filtrare",
  "Iperammoniemia cronica con encefalopatia nel soggetto sano",
  "Sindrome metabolica, per i grassi saturi che le accompagnano",
  ], 3,
  "Il metabolismo degli amminoacidi solforati richiama calcio e fosfato dalle ossa e aumenta l'escrezione renale di calcio; si aggiungono IGF-1, carico renale e, per le proteine animali, i grassi saturi. In un fegato sano il ciclo dell'urea smaltisce l'ammoniaca: l'iperammoniemia non è una conseguenza della dieta.")

q("u1212-134", C, "f", "251", "Che cosa indica un aumento dell'azotemia?", [
  "Un aumento della sintesi proteica nel muscolo",
  "Una ridotta filtrazione renale",
  "Un deficit di un enzima del ciclo dell'urea",
  "Un eccesso di ammoniaca libera nel liquor",
  "Un aumento dell'acido urico, come nella gotta",
  ], 1,
  "L'azotemia misura l'azoto dell'urea nel sangue: se il rene filtra poco, l'urea si accumula. Un difetto del ciclo dell'urea dà invece urea bassa e ammoniaca alta.")

q("u1212-135", C, "l", "252", "Quale intermedio si forma nella reazione della glutammina sintetasi?", [
  "γ-Glutammilfosfato",
  "Carbossilfosfato",
  "N-acetilglutammato",
  "Glutammil-AMP",
  "Carbamil glutammato",
  ], 0,
  "L'ATP fosforila il carbossile γ del glutammato (γ-glutammilfosfato); lo ione ammonio sostituisce poi il fosfato e si forma la glutammina. Il carbossilfosfato è l'intermedio della CPS I.")

q("u1212-136", C, "h", "253", "L'ammoniaca prodotta dal microbiota arriva al fegato con il sangue portale. Come viene gestita nel lobulo, secondo la sbobina?", [
  "Tutta negli epatociti perivenosi, che fanno il ciclo dell'urea; i periportali non la toccano",
  "Tutta nei periportali, sotto forma di glutammina, che poi il rene trasforma in urea",
  "Quasi tutta diventa urea nei periportali; quella che sfugge, glutammina nei perivenosi",
  "Viene coniugata al glucuronato negli epatociti periportali ed eliminata con la bile",
  "Viene ossidata a nitrato negli epatociti perivenosi ed eliminata con le urine",
  ], 2,
  "Gli epatociti periportali, che ricevono per primi il sangue portale, fanno il ciclo dell'urea; l'ammoniaca che sfugge viene fissata come glutammina dagli epatociti perivenosi. La glutammina può poi andare al rene, dove la glutamminasi libera NH₄⁺ eliminato con le urine.",
  note="Sbobina di Biochimica II, p. 253: c'è scritto che la glutammina arrivata al rene «viene metabolizzata dalla glutamminasi e si forma urea»; la versione corretta è che nel rene la glutamminasi libera NH₄⁺, eliminato con le urine insieme a un protone (il rene non fa il ciclo dell'urea), come la sbobina stessa dice poco dopo (Lehninger).")

q("u1212-137", C, "a", "253", "In un paziente con iperammoniemia, perché anche l'urea che diffonde nell'intestino contribuisce all'ammoniaca circolante?", [
  "L'urea viene riassorbita e riconvertita in ammoniaca dall'arginasi epatica",
  "L'urea inibisce la CPS I e blocca così l'organicazione dell'ammoniaca",
  "La glutamminasi intestinale scinde l'urea in glutammato e ammoniaca",
  "L'urea viene ridotta ad ammoniaca dalla glutammato deidrogenasi",
  "L'ureasi dei batteri intestinali la scinde in ammoniaca e bicarbonato",
  ], 4,
  "I batteri intestinali hanno l'ureasi (assente nell'uomo), che riconverte l'urea in ammoniaca e bicarbonato; l'ammoniaca torna al fegato con il sangue portale. Per questo nell'iperammoniemia si danno lassativi per ridurre la carica batterica.")

# ── Folato, metionina e anemie (pp. 265–272) ─────────────────────────────
C = "m8-folato"

q("u1212-138", C, "m", "265", "Che cosa fa l'enzima di scissione della glicina?", [
  "Trasforma la glicina in serina usando l'N5-metil-THF e la vitamina B12",
  "Scinde la glicina in CO₂ e NH₄⁺ (con NAD⁺) e carica il THF come metilen-THF",
  "Decarbossila la glicina a metilammina usando il piridossal fosfato come coenzima",
  "Unisce la glicina al succinil-CoA per formare il δ-amminolevulinato dell'eme",
  "Unisce la glicina all'arginina per formare il guanidinoacetato della creatina",
  ], 1,
  "È un sistema NAD⁺-dipendente che libera CO₂ e NH₄⁺ e trasferisce il CH₂ della glicina sul THF (N5,N10-metilen-THF): è la seconda via, oltre alla serina idrossimetiltransferasi, per caricare il THF. Le ultime due opzioni descrivono l'inizio della sintesi dell'eme e della creatina.")

q("u1212-139", C, "a", "267–268", "Quale sequenza descrive il ciclo dei metili che rigenera la metionina?", [
  "Metionina → omocisteina → SAM → S-adenosilomocisteina → metionina (metilen-THF)",
  "SAM → metionina → omocisteina → cistationina → SAM (con la vitamina B6)",
  "Metionina → cisteina → omocisteina → SAM → metionina (con il folato)",
  "Metionina → SAM → S-adenosilomocisteina → omocisteina → metionina (B12)",
  "Omocisteina → SAM → metionina → S-adenosilomocisteina → omocisteina (con la B12)",
  ], 3,
  "La metionina reagisce con l'ATP (persi tutti e tre i fosfati) e forma la SAM; ceduto il metile resta la S-adenosilomocisteina, che un'idrolasi scinde in adenosina e omocisteina; la metionina sintasi (vitamina B12) rimetila l'omocisteina con il metile dell'N5-metil-THF.")

q("u1212-140", C, "a", "268", "Nella via che porta dall'omocisteina alla cisteina, da dove vengono lo zolfo e lo scheletro carbonioso della cisteina?", [
  "Lo zolfo dalla metionina, lo scheletro carbonioso dalla serina",
  "Lo zolfo dalla serina, lo scheletro carbonioso dall'omocisteina",
  "Lo zolfo dal glutatione, lo scheletro dall'α-chetobutirrato",
  "Sia lo zolfo sia lo scheletro carbonioso, entrambi dalla metionina",
  "Lo zolfo dal solfato inorganico, lo scheletro dal piruvato",
  ], 0,
  "La cistationina β-sintasi (PLP) unisce omocisteina e serina in cistationina; la cistationina liasi (PLP) la taglia a livello dello zolfo in cisteina, α-chetobutirrato e NH₄⁺. Lo zolfo dell'omocisteina resta sulla catena della serina; il resto dell'omocisteina esce come α-chetobutirrato.")

q("u1212-141", C, "f", "268", "Quali segni sono tipici dell'omocistinuria da deficit di cistationina β-sintasi?", [
  "Urine scure che anneriscono all'aria e artrite delle grandi articolazioni",
  "Urine all'odore di sciroppo d'acero, acidosi e coma nel neonato",
  "Lussazione del cristallino, osteoporosi, arteriopatia precoce",
  "Calcoli urinari di cistina e perdita di lisina e arginina nelle urine",
  "Fotosensibilità, atassia, nistagmo e sintomi simili alla pellagra",
  ], 2,
  "Senza cistationina β-sintasi la metionina non viene degradata a cisteina e l'omocisteina si accumula. Le altre opzioni descrivono alcaptonuria, malattia delle urine a sciroppo d'acero, cistinuria e malattia di Hartnup.")

q("u1212-142", C, "h", "269–271", "Una donna vegana da anni ha anemia con globuli rossi grandi, omocisteina alta, formicolii e atassia. Quale carenza è più probabile e perché?", [
  "Folato: si perde con la cottura e blocca la cistationina β-sintasi",
  "Vitamina B12: manca nei vegetali e spiega anche i sintomi nervosi",
  "Ferro: la sideropenia dà globuli rossi grandi e danni ai nervi periferici",
  "Vitamina B6: senza PLP la metionina sintasi non rimetila l'omocisteina",
  "Piruvato chinasi: l'eritrocita senza ATP diventa grande e poi si rompe",
  ], 1,
  "La B12 è sintetizzata dai batteri e i vegetali non ne forniscono. Senza B12 la metionina sintasi non rimetila l'omocisteina (che sale) e il folato resta intrappolato come N5-metil-THF (anemia megaloblastica); in più compaiono sintomi neurologici, assenti nella sola carenza di folato. La sideropenia dà globuli rossi piccoli; la metionina sintasi usa la B12, non il PLP.")

q("u1212-143", C, "f", "272", "Perché l'insufficienza renale cronica causa anemia, secondo la sbobina?", [
  "Perché il rene perde il ferro con le urine",
  "Perché il rene non riassorbe più la vitamina B12",
  "Perché l'urea alta ossida l'emoglobina",
  "Perché il rene produce meno eritropoietina",
  "Perché il rene non attiva più il folato",
  ], 3,
  "L'eritropoietina, che stimola la produzione dei globuli rossi, è prodotta dal rene: nell'insufficienza renale cala e compare anemia.")

# ── Vie specializzate e glicina (pp. 273–277) ────────────────────────────
C = "m8-vie"

q("u1212-144", C, "h", "273–276", "In un'ipotetica carenza di S-adenosilmetionina, quale gruppo di molecole ne risentirebbe tutto, secondo le vie della sbobina?", [
  "Adrenalina, dopamina, serotonina e GABA",
  "Adrenalina, creatina, melatonina e spermidina",
  "Creatina, istamina, noradrenalina e GABA",
  "Melatonina, serotonina, noradrenalina e spermina",
  "Spermidina, istamina, L-DOPA e creatina",
  ], 1,
  "La SAM metila la noradrenalina ad adrenalina, il guanidinoacetato a creatina e l'acetilserotonina a melatonina, e cede parte del suo scheletro per spermidina e spermina. Dopamina, noradrenalina, serotonina, GABA, istamina e L-DOPA si formano con idrossilazioni e decarbossilazioni, senza SAM.")

q("u1212-145", C, "m", "277", "Quali amminoacidi forniscono atomi per le basi puriniche e quali per le pirimidiniche, secondo la sbobina?", [
  "Purine: glicina, serina e cisteina; pirimidine: glutammato e lisina",
  "Purine: aspartato, arginina e lisina; pirimidine: glicina e la glutammina libera",
  "Purine: glutammina, alanina e serina; pirimidine: glicina e aspartato",
  "Purine: metionina, glicina e treonina; pirimidine: serina e l'aspartato libero",
  "Purine: glutammina, glicina e aspartato; pirimidine: glutammina e aspartato",
  ], 4,
  "Nelle purine entrano glutammina, glicina (intera) e aspartato; nelle pirimidine glutammina (tramite la carbamil fosfato sintetasi II) e aspartato.")

q("u1212-146", C, "m", "277", "Quale di questi NON è un destino della glicina elencato nella sbobina?", [
  "Sintesi delle catecolammine",
  "Conversione in serina",
  "Formazione dell'eme",
  "Formazione della creatina",
  "Sintesi delle basi puriniche",
  ], 0,
  "Le catecolammine derivano dalla tirosina. La glicina si converte in serina, viene scissa per caricare il THF, si condensa con il succinil-CoA (eme) e con l'arginina (creatina) ed entra nell'anello delle purine.")

# ── Ormoni e mediatori locali (pp. 298–306) ──────────────────────────────
q("u1212-147", "m9-calcio", "a", "298", "Che cosa succede alla captazione del Ca²⁺ nel mitocondrio se un disaccoppiante annulla il gradiente della membrana interna?", [
  "Aumenta, perché il Ca²⁺ entra in antiporto con i protoni che rientrano",
  "Non cambia, perché il Ca²⁺ entra con una pompa che consuma ATP",
  "Aumenta, perché il Ca²⁺ segue l'ATP prodotto dalla glicolisi citosolica",
  "Diminuisce, perché il Ca²⁺ entra grazie al gradiente elettrochimico",
  "Diminuisce, perché il disaccoppiante lega il Ca²⁺ nel citosol",
  ], 3,
  "Secondo la sbobina il Ca²⁺ entra nel mitocondrio grazie al gradiente elettrochimico generato dalla fosforilazione ossidativa (la matrice è negativa; il trasporto è un uniporto: non è nelle sbobine). Senza gradiente entra poco Ca²⁺ e non si attivano PDH, isocitrato DH e α-chetoglutarato DH.")

q("u1212-148", "m9-steroidi", "a", "300", "Come si lega al DNA il recettore di un ormone steroideo attivato?", [
  "Come monomero, con un'elica-giro-elica, su qualsiasi sequenza ricca di GC",
  "Non serve: l'ormone libero entra nel solco minore e attiva la trascrizione",
  "Come dimero, con dita di zinco, su un elemento di risposta palindromo",
  "Come tetramero legato alla chaperon, che si stacca solo a trascrizione finita",
  "Tramite l'AMPc, che lo accompagna al promotore insieme al fattore CREB",
  ], 2,
  "Legato l'ormone, il recettore si libera dalla chaperon, dimerizza e riconosce con i motivi a dita di zinco un elemento di risposta formato da due semisiti invertiti (palindromo), poi recluta i coattivatori.",
  note="Sbobina di Biochimica II, p. 300: c'è scritto che si favorisce «la dimerizzazione dell'ormone» e che la sequenza palindroma serve «per poter riconoscere gli ormoni tiroidei»; la versione corretta è che dimerizza il recettore e che la sequenza palindroma è l'elemento di risposta riconosciuto dal dimero del recettore steroideo (Lehninger).")

q("u1212-149", "m9-locali", "f", "306", "Che cosa produce l'ossido nitrico sintasi a partire dall'arginina?", [
  "NO e ornitina, consumando un ATP",
  "NO e urea, consumando acqua",
  "NO e creatina, con la SAM",
  "NO e citrullina (NADPH, O₂)",
  "NO e glutammato, con il NAD⁺",
  ], 3,
  "La NO sintasi ossida l'arginina con O₂ e NADPH a citrullina e NO. Ornitina e urea sono invece i prodotti dell'arginasi.")

"""Giro 2026-12-05, blocco 1 – Biochimica I, argomenti meno coperti: macromolecole (p. 7),
amminoacidi: struttura e classificazione (pp. 11–16), struttura secondaria (pp. 28–32, 214),
tecniche (pp. 23, 53), analisi delle proteine (pp. 104–108), localizzazione delle vie e marcatori
(pp. 128–129), fibrinolisi (p. 181), legame glicosidico (pp. 186–189), glicoproteine (pp. 192–194),
steroidi (pp. 207–208), vitamine A e D (pp. 217–219), digestione dei grassi (pp. 219–221),
topologia del DNA (pp. 231–233, 238)."""
from bank_common import q as _q

S = "Biochimica I"


def q(*a, **k):
    k.setdefault("src", S)
    _q(*a, **k)


# ── Metabolismo e macromolecole (p. 7) ───────────────────────────────────
C = "d1-metabolismo"

q("u1205-001", C, "m", "7", "Quali sono, secondo la sbobina, le tre funzioni principali dei polisaccaridi?", [
  "Riserva di energia, trasmissione dell'informazione genetica, catalisi",
  "Isolamento termico, componenti delle membrane, precursori degli ormoni",
  "Riserva, pareti di piante e batteri, legame a proteine di altre cellule",
  "Trasporto dell'ossigeno, contrazione muscolare e difesa con gli anticorpi",
  "Componenti delle membrane, riserva di energia e segnali intercellulari",
  ], 2,
  "Riserva (amido, glicogeno), componenti strutturali delle pareti cellulari di piante e batteri ed elementi extracellulari che legano proteine di altre cellule. Membrane, riserva e segnali intercellulari sono invece le tre funzioni dei lipidi.")

q("u1205-002", C, "f", "7", "Come definisce la sbobina il genoma?", [
  "L'insieme di tutte le proteine che una cellula esprime in un dato momento",
  "L'insieme dei geni trascritti attivamente in un determinato tessuto",
  "L'insieme delle molecole di RNA messaggero presenti in una cellula",
  "La sola parte del DNA che codifica proteine, esclusi gli introni",
  "L'intera sequenza del DNA di una cellula, o dell'RNA nei virus a RNA",
  ], 4,
  "Il genoma è l'intera sequenza del DNA di una cellula (dell'RNA nel caso dei virus a RNA). L'insieme delle proteine funzionanti è il proteoma.")

q("u1205-003", C, "m", "7", "Quale affermazione sugli acidi nucleici è corretta secondo la sbobina?", [
  "Conservano l'informazione genetica, e tutti gli RNA fanno solo da stampo per le proteine",
  "Conservano e trasmettono l'informazione; alcuni RNA sono strutturali o catalitici",
  "Sono polimeri di amminoacidi che conservano e trasmettono l'informazione genetica",
  "Sono la principale riserva di energia della cellula, insieme a carboidrati e lipidi",
  "Sono polimeri di nucleotidi con funzione solo strutturale, come nelle pareti",
  ], 1,
  "DNA e RNA sono polimeri di nucleotidi che conservano e trasmettono l'informazione genetica; alcuni RNA hanno anche funzione strutturale e catalitica.")

# ── Proprietà strutturali degli amminoacidi (pp. 11–15) ──────────────────
C = "d2-strutturali"

q("u1205-004", C, "l", "11", "Quale fu il primo amminoacido a essere scoperto, e da dove prende il nome?", [
  "Glutammato, trovato per la prima volta nel glutine del grano",
  "Glicina, chiamata così per il suo sapore dolciastro",
  "Tirosina, isolata per la prima volta dal formaggio",
  "Asparagina, trovata per la prima volta negli asparagi",
  "Cisteina, isolata per la prima volta da calcoli vescicali",
  ], 3,
  "Il primo amminoacido scoperto fu l'asparagina, trovata negli asparagi; il glutammato prende il nome dal glutine, ma fu scoperto dopo. Le altre etimologie sono vere ma riguardano amminoacidi scoperti più tardi (non è nelle sbobine, Lehninger).")

q("u1205-005", C, "m", "11", "Come si indicano gli atomi di carbonio di un amminoacido?", [
  "Il C1 è il carbossilico; dal Cα in poi si usano le lettere greche",
  "Il C1 è il Cα; il carbonio carbossilico è indicato come carbonio ω",
  "Il C1 è l'ultimo della catena laterale; il Cα è l'ultimo carbonio numerato",
  "Il C1 è il carbonio legato al gruppo amminico, che coincide con il carbonio β",
  "Il C1 è il carbossilico; le lettere greche partono dal primo carbonio di R",
  ], 0,
  "Il carbonio 1 è quello del gruppo carbossilico; il carbonio successivo è il Cα, e i carboni del gruppo R proseguono con β, γ, δ… L'ultimo distrattore sposterebbe tutte le lettere di una posizione.")

q("u1205-006", C, "f", "11–12", "Nella rappresentazione degli amminoacidi descritta dalla sbobina (proiezione di Fischer), come si dispongono i legami?", [
  "Verticali quelli verso l'osservatore, orizzontali quelli che si allontanano",
  "Tutti sul piano del foglio, senza alcuna indicazione della profondità",
  "Orizzontali quelli verso l'osservatore, verticali quelli che si allontanano",
  "Orizzontali i legami del Cα, verticali quelli della catena laterale R",
  "Il gruppo amminico sempre in alto e il carbossilico sempre a sinistra",
  ], 2,
  "Si mettono orizzontali i legami che puntano verso l'osservatore e verticali quelli diretti dal lato opposto; negli L-amminoacidi il gruppo α-amminico risulta a sinistra.")

q("u1205-007", C, "h", "13", "La L-serina ha configurazione S, la L-cisteina R, pur avendo i sostituenti disposti nello spazio allo stesso modo. Perché?", [
  "La L-cisteina ha il gruppo amminico a destra nella proiezione di Fischer",
  "Nella Ser il –CH₂OH supera il –COOH in priorità, perché ha più ossigeni",
  "La cisteina ha due centri chirali, mentre la serina ne ha soltanto uno",
  "Nella Cys il –CH₂SH supera il –COOH, perché lo zolfo pesa più dell'ossigeno",
  "Nella cisteina il gruppo –SH è ionizzato a pH 7 e ne inverte la configurazione",
  ], 3,
  "Il sistema R,S si basa sulle priorità dei sostituenti, non sulla loro posizione: nella cisteina il –CH₂SH, con lo zolfo, supera il –COOH e il verso diventa orario (R); nella serina il –CH₂OH resta sotto il –COOH e la configurazione è S.")

q("u1205-008", C, "f", "15", "L'ibuprofene è venduto come miscela racemica. Che cosa contiene?", [
  "Solo l'eutomero, ottenuto per sintesi chirale",
  "Eutomero e distomero in parti uguali",
  "Solo il distomero, che è la forma attiva",
  "Due diastereoisomeri in rapporto variabile",
  "Una sola forma, priva di centri chirali",
  ], 1,
  "Una miscela racemica contiene i due enantiomeri in quantità uguali: l'eutomero attivo e il distomero, che nell'ibuprofene è inattivo o talvolta ha effetti opposti.")

# ── Classificazione degli amminoacidi (pp. 14–16) ────────────────────────
C = "d2-classificazione"

q("u1205-009", C, "f", "14, 19", "In quale classe rientrano lisina, arginina e istidina?", [
  "Polari non carichi",
  "Carichi negativamente (dicarbossilici)",
  "Aromatici",
  "Apolari alifatici",
  "Carichi positivamente (basici)",
  ], 4,
  "Hanno catene laterali con gruppi che legano protoni; lisina e arginina sono protonate a pH 7, l'istidina ha un pKa vicino a 6 ed è per questo versatile nella catalisi.")

q("u1205-010", C, "m", "14, 22", "Quale abbinamento tra amminoacido e gruppo della catena laterale è corretto?", [
  "Arginina – gruppo guanidinico",
  "Istidina – gruppo indolico",
  "Triptofano – gruppo imidazolico",
  "Tirosina – gruppo tiolico",
  "Asparagina – gruppo carbossilico",
  ], 0,
  "Il triptofano ha l'indolo e l'istidina l'imidazolo (come nella sbobina); la tirosina ha un fenolo e l'asparagina un'ammide. Il nome «guanidinico» non è nelle sbobine (Lehninger).")

q("u1205-011", C, "a", "14, 16", "Quale sostituzione in una proteina cambia meno le proprietà della catena laterale?", [
  "Lisina → glutammato",
  "Leucina → aspartato",
  "Aspartato → glutammato",
  "Treonina → fenilalanina",
  "Glicina → triptofano",
  ], 2,
  "Aspartato e glutammato sono entrambi carichi negativamente a pH 7 e differiscono solo per un CH₂: restano nella stessa classe. Lys → Glu inverte la carica, Leu → Asp mette una carica in un residuo apolare.")

# ── Struttura secondaria (pp. 28–32) ─────────────────────────────────────
C = "d3-secondaria"

q("u1205-012", C, "f", "31", "Come sono disposte le catene laterali in un foglietto β?", [
  "Tutte verso l'interno, tra due filamenti adiacenti",
  "Tutte verso l'esterno, a raggiera intorno a un asse",
  "Tutte dallo stesso lato del piano del foglietto",
  "Alternate sopra e sotto il piano del foglietto",
  "Impegnate nei legami a idrogeno tra i filamenti",
  ], 3,
  "Nella conformazione a zig-zag ogni piano è definito da un legame peptidico in trans, e le catene laterali sporgono alternativamente sopra e sotto. I legami a idrogeno coinvolgono solo C=O e N–H dello scheletro.")

q("u1205-013", C, "m", "28, 31", "Che cosa distingue un foglietto β parallelo da uno antiparallelo?", [
  "Il tipo di legame che unisce i filamenti: idrogeno o disolfuro",
  "Il verso N→C dei filamenti affiancati: uguale oppure opposto",
  "La posizione delle catene laterali: dentro o fuori dal foglietto",
  "Il numero di residui per giro: 3,6 contro 3,0",
  "La configurazione del legame peptidico: trans o cis",
  ], 1,
  "Due filamenti si affiancano con la stessa direzione (dall'estremità amminica alla carbossilica) nel foglietto parallelo e con direzione opposta nell'antiparallelo; in entrambi i casi il legame peptidico è in trans e il foglietto è stabilizzato da legami a idrogeno.")

q("u1205-014", C, "m", "31–32", "Nel ripiegamento β, oltre al legame tra il C=O del residuo i e l'N–H del residuo i+3, quale altro legame a idrogeno descrive la sbobina?", [
  "Tra la catena laterale del residuo i+2 (glicina) e un C=O",
  "Tra la catena laterale del residuo i+1 (prolina) e un N–H",
  "Tra due cisteine in posizione i e i+3, unite da un ponte disolfuro",
  "Tra la catena laterale del residuo i+3 (lisina) e un C=O",
  "Tra la catena laterale del residuo i (Ser, Thr o Asn) e un N–H",
  ], 4,
  "Il legame a idrogeno può formarsi anche tra la catena laterale del residuo i (serina, treonina o asparagina) e un gruppo N–H. La glicina in i+2 non ha catena laterale e l'azoto della prolina non porta idrogeno.")

q("u1205-015", C, "a", "29", "Perché nelle proteine le α-eliche sono quasi sempre destrorse?", [
  "Con gli L-amminoacidi è la forma favorita; la sinistrorsa è molto rara",
  "I ribosomi ruotano la catena in senso orario durante la sintesi proteica",
  "Solo nell'elica destrorsa le catene laterali possono puntare verso l'interno",
  "Nell'elica sinistrorsa il legame peptidico dovrebbe stare in configurazione cis",
  "Solo l'elica destrorsa forma legami a idrogeno tra i gruppi C=O e N–H",
  ], 0,
  "Nelle proteine fatte di L-amminoacidi le eliche destrorse si formano naturalmente, le sinistrorse sono molto più rare perché meno stabili. In entrambe le eliche le catene laterali puntano verso l'esterno e il legame peptidico è in trans.")

q("u1205-016", C, "a", "30, 214", "Un'α-elica deve attraversare uno strato idrofobico spesso circa 30 Å. Con 3,6 residui e 5,4 Å per giro, quanti residui servono come minimo?", [
  "Circa 6",
  "Circa 11",
  "Circa 20",
  "Circa 36",
  "Circa 54",
  ], 2,
  "L'elica sale di 5,4 / 3,6 = 1,5 Å per residuo: 30 / 1,5 = 20 residui. È coerente con la sbobina, che a p. 214 indica almeno 21 amminoacidi (5–6 giri) per un tratto transmembrana.")

# ── Tecniche per lo studio delle proteine (pp. 23, 53) ───────────────────
C = "d3-tecniche"

q("u1205-017", C, "f", "23", "Secondo la sbobina, come si può far precipitare selettivamente una proteina?", [
  "Aggiungendo SDS, che riveste la proteina di cariche negative",
  "Sottoponendola a dialisi contro una soluzione tampone",
  "Facendola passare su una colonna a esclusione molecolare",
  "Variando pH o temperatura, oppure aggiungendo determinati sali",
  "Trattandola con β-mercaptoetanolo per ridurre i ponti disolfuro",
  ], 3,
  "Le proteine possono precipitare selettivamente con cambiamenti di pH, di temperatura o con l'aggiunta di sali. La dialisi separa le proteine dalle piccole molecole sfruttando le dimensioni.")

q("u1205-018", C, "a", "53", "Un epatocita e un adipocita della stessa persona hanno lo stesso genoma. Perché il loro proteoma è diverso?", [
  "L'adipocita perde durante il differenziamento una parte dei geni dell'epatocita",
  "Il proteoma dipende da quali geni la cellula esprime, in base a tessuto e momento",
  "Il proteoma è fisso nell'individuo, ma le proteine si degradano a velocità diverse",
  "Ogni tessuto possiede un codice genetico leggermente diverso per gli stessi codoni",
  "Le proteine dell'adipocita derivano tutte dal fegato e vengono importate dal sangue",
  ], 1,
  "Le proteine sono sintetizzate con un ordine temporale preciso e in modo tessuto-specifico: il proteoma è l'espressione funzionale del genoma, non una caratteristica fissa.")

# ── Tecniche di analisi delle proteine (pp. 99, 104–108) ─────────────────
C = "d5-analisi"

q("u1205-019", C, "h", "104", "In un gel non denaturante due proteine hanno la stessa carica netta e la stessa massa, ma una è globulare e l'altra molto allungata. Quale migra più lentamente?", [
  "Quella globulare: è compatta e trattiene più acqua di solvatazione",
  "Nessuna: a parità di carica e massa le due proteine migrano allo stesso modo",
  "Quella allungata: ha un rapporto carica/massa minore della globulare",
  "Quella globulare: incontra più attrito perché ha un diametro maggiore",
  "Quella allungata: ha un coefficiente frizionale maggiore",
  ], 4,
  "La mobilità elettroforetica è μ = v/E = q/f, e il coefficiente frizionale f dipende da dimensione, forma, solvatazione e viscosità del mezzo: a parità di carica, la forma allungata aumenta f e rallenta la proteina.")

q("u1205-020", C, "l", "105", "Quali reagenti indica la sbobina per preparare il gel di poliacrilammide?", [
  "Acrilammide, persolfato e metilenbisacrilammide",
  "Acrilammide, sodio dodecilsolfato e β-mercaptoetanolo",
  "Agarosio, persolfato e bromuro di etidio",
  "Acrilammide, imidazolo e solfato d'ammonio",
  "Agarosio, metilenbisacrilammide e urea",
  ], 0,
  "L'acrilammide polimerizza in presenza di persolfato (che avvia la reazione) e di metilenbisacrilammide, che unisce le catene e crea i pori. SDS e mercaptoetanolo si aggiungono al campione, non servono a formare il gel.")

q("u1205-021", C, "a", "107", "Nell'isoelettrofocalizzazione, perché una proteina smette di migrare in un punto preciso del capillare?", [
  "Raggiunge la zona in cui i pori del gel diventano più piccoli delle sue dimensioni",
  "Si lega agli anfoliti, che la neutralizzano e la trattengono in modo irreversibile",
  "Raggiunge la zona in cui il pH è uguale al suo pI e la sua carica netta si annulla",
  "Viene denaturata dall'SDS, che la riveste di cariche e ne blocca la migrazione",
  "Raggiunge il polo positivo, dove perde tutte le cariche negative che possedeva",
  ], 2,
  "Gli anfoliti creano zone a pH diverso; la proteina migra finché arriva al pH uguale al suo punto isoelettrico, dove ha carica netta 0 e non è più attratta da nessuno dei due poli.")

q("u1205-022", C, "m", "107–108", "Che cosa distingue l'ESI dal MALDI nella spettrometria di massa?", [
  "Nell'ESI la proteina è inclusa in una matrice colpita da un laser ultravioletto",
  "Nell'ESI le proteine vengono prima separate per pI e poi per massa in un gel",
  "Nell'ESI non si formano ioni: si misura la massa delle molecole neutre",
  "Nell'ESI la proteina esce da un capillare in goccioline che si volatilizzano",
  "Nell'ESI la proteina viene riconosciuta da un anticorpo legato a un enzima",
  ], 3,
  "Nell'ESI la proteina viene iniettata attraverso un capillare sotto voltaggio in goccioline che si volatilizzano, e lì si ionizza; nel MALDI è il laser a colpire la matrice che contiene la proteina. In entrambi i casi si analizza il rapporto massa/carica.")

q("u1205-023", C, "h", "99, 105", "Una proteina nativa risulta di circa 120 kDa in gel filtrazione; in SDS-PAGE dà una sola banda di 60 kDa, sia con sia senza β-mercaptoetanolo. Che cosa puoi concludere?", [
  "È un omodimero di due subunità da 60 kDa unite da un ponte disolfuro",
  "È un omodimero di due subunità da 60 kDa unite da legami non covalenti",
  "È un tetramero di quattro subunità da 30 kDa unite in coppie da ponti disolfuro",
  "È un eterodimero di due catene diverse da 30 kDa unite da ponti disolfuro",
  "È un monomero da 120 kDa che l'SDS taglia in due frammenti uguali",
  ], 1,
  "L'SDS rompe le interazioni non covalenti e il riducente i ponti disolfuro: se la banda è 60 kDa anche senza riducente, le due subunità uguali non sono legate covalentemente. Con un ponte disolfuro, senza riducente si vedrebbe una banda da 120 kDa.")

# ── Localizzazione delle vie ed enzimi come marcatori (pp. 128–129) ──────
C = "d6-marcatori"

q("u1205-024", C, "f", "128", "In quale compartimento la sbobina colloca la degradazione delle biomolecole complesse?", [
  "Nei mitocondri",
  "Nel citosol",
  "Nel nucleo",
  "Nel reticolo endoplasmatico liscio",
  "Nei lisosomi",
  ], 4,
  "Mitocondri: ciclo di Krebs, ossidazione degli acidi grassi e decarbossilazione del piruvato; citosol: glicolisi, via dell'HMP e sintesi degli acidi grassi; lisosomi: degradazione di biomolecole complesse.")

q("u1205-025", C, "l", "128", "La sbobina colloca nel citosol, insieme a glicolisi e sintesi degli acidi grassi, la «via dell'HMP». Di quale via si tratta?", [
  "Lo shunt dell'esoso monofosfato, cioè la via dei pentoso fosfati",
  "La via dell'idrossimetilglutaril-CoA, che porta al colesterolo",
  "La via dell'eme, che sintetizza le porfirine a partire dalla glicina",
  "La via degli esosi mucopolisaccaridi, che produce glicosamminoglicani",
  "La via dell'idrossiprolina, che degrada il collagene nel citosol",
  ], 0,
  "HMP sta per hexose monophosphate (shunt dell'esoso monofosfato), altro nome della via dei pentoso fosfati, citosolica. Lo scioglimento della sigla non è nelle sbobine (Lehninger).")

q("u1205-026", C, "a", "129", "Perché anche nel sangue di una persona sana si misura una piccola attività di enzimi tipici dei tessuti?", [
  "Questi enzimi vengono secreti apposta per catalizzare reazioni nel plasma",
  "Il fegato sintetizza copie di tutti gli enzimi tissutali e le immette in circolo",
  "Con il normale ricambio cellulare il contenuto delle cellule passa nel sangue",
  "Gli enzimi tissutali sono prodotti dagli eritrociti, che non hanno organelli",
  "Sono enzimi assorbiti con la dieta e passati intatti attraverso l'intestino",
  ], 2,
  "I tessuti si rinnovano di continuo e con il ricambio cellulare il contenuto delle cellule, enzimi compresi, si riversa nel sangue. Dopo un danno questo passaggio aumenta, ed è ciò che rende gli enzimi utili come marcatori.")

# ── Inibitori della coagulazione e fibrinolisi (p. 181) ──────────────────
C = "d8-fibrinolisi"

q("u1205-027", C, "f", "181", "Quale enzima è considerato l'attivatore fisiologico della fibrinolisi?", [
  "La streptochinasi di origine batterica",
  "La trombomodulina esposta dall'endotelio",
  "L'antitrombina potenziata dall'eparina",
  "L'attivatore tissutale del plasminogeno (t-PA)",
  "Il fattore XIIIa, una transglutamminasi del plasma",
  ], 3,
  "Il t-PA lega il plasminogeno e lo attiva a plasmina, che degrada la rete di fibrina. Urochinasi (rene) e streptochinasi partecipano anch'esse, ma l'attivatore fisiologico è il t-PA.")

q("u1205-028", C, "m", "181", "A quale classe di enzimi appartiene la plasmina?", [
  "Aspartil-proteasi, come la pepsina",
  "Serin-proteasi, come la trombina",
  "Metallo-proteasi, come la collagenasi",
  "Transglutamminasi, come il fattore XIII",
  "Ossidoreduttasi, come la VKOR",
  ], 1,
  "La sbobina la definisce «anch'essa una proteasi a serina», come i fattori attivati della cascata e la trombina; deriva per proteolisi dal plasminogeno.")

q("u1205-029", C, "a", "181", "La proteina C attivata, con la proteina S, taglia i fattori Va e VIIIa. Quali reazioni ne risultano rallentate?", [
  "La conversione del fibrinogeno in fibrina e la stabilizzazione da parte del XIIIa",
  "L'attivazione del plasminogeno da parte del t-PA e dell'urochinasi",
  "La carbossilazione dei fattori II, VII, IX e X nel fegato",
  "L'adesione delle piastrine al collagene mediata dal fattore di von Willebrand",
  "L'attivazione del X da parte del IXa e della protrombina da parte del Xa",
  ], 4,
  "Va e VIIIa sono cofattori che accelerano le reazioni catalizzate dal fattore IX e dal fattore X: il VIIIa assiste il IXa nell'attivare il X, il Va assiste il Xa nell'attivare la protrombina.")

q("u1205-030", C, "h", "181", "Un paziente con deficit ereditario di antitrombina ha una trombosi venosa e risponde poco all'eparina. Come si spiega?", [
  "L'eparina agisce potenziando l'antitrombina: se questa manca, l'effetto si riduce",
  "L'eparina blocca la vitamina K epossido reduttasi, che nel deficit è iperattiva",
  "L'eparina attiva la proteina C, che senza antitrombina non può legare la proteina S",
  "L'antitrombina serve a trasportare l'eparina nel sangue fino al sito del trombo",
  "Nel deficit di antitrombina il plasminogeno non viene attivato dall'eparina",
  ], 0,
  "L'antitrombina inattiva trombina, IXa e Xa e l'eparina ne potenzia l'azione: senza antitrombina l'eparina ha poco su cui agire. È il warfarin, non l'eparina, a bloccare l'enzima della vitamina K. La resistenza all'eparina come quadro clinico non è nelle sbobine.")

# ── Legame glicosidico e disaccaridi (pp. 186–189) ───────────────────────
C = "d9-glicosidico"

q("u1205-031", C, "m", "189", "Quale caratteristica dei carboidrati, secondo la sbobina, rende possibili le molecole ramificate?", [
  "La presenza di due carboni anomerici per ogni residuo, uno in C1 e uno in C4",
  "La capacità del C1 di formare due legami glicosidici contemporaneamente",
  "I tanti gruppi OH, in particolare quello del C6, liberi di legarsi",
  "La presenza di gruppi amminici che uniscono i residui con legami ammidici",
  "Il legame β(1→4), che costringe ogni residuo a ruotare di 180° sul precedente",
  ], 2,
  "I numerosi ossidrili, soprattutto quello del C6, possono reagire con il carbonio anomerico di un altro residuo formando il legame (1→6) del punto di ramificazione. Ogni residuo ha un solo carbonio anomerico.")

q("u1205-032", C, "a", "188", "Nel lattosio, in quale configurazione si trova il carbonio anomerico libero del glucosio?", [
  "Sempre α, perché il galattosio è legato con un legame β",
  "Sempre β, perché il glucosio in soluzione è soprattutto β",
  "Non ha configurazione: nel lattosio il C1 del glucosio è un acetale",
  "Può essere α o β: l'anello si apre e si richiude (mutarotazione)",
  "Sempre α, perché solo l'anomero α riduce il reattivo di Fehling",
  ], 3,
  "Il C1 del glucosio non è impegnato nel legame: resta un emiacetale, l'anello si apre e si richiude e i due anomeri si interconvertono. Proprio perché l'anello può aprirsi, il lattosio è riducente.",
  note="Sbobina di Biochimica I, p. 188: c'è scritto che il lattosio resta riducente perché «mantiene il carbonio 1 dell'anomero α disponibile all'ossidazione»; la versione corretta è che il C1 libero del glucosio può essere sia α sia β per mutarotazione, per questo il lattosio si scrive Gal(β1→4)Glc senza indicare l'anomero del glucosio (Lehninger).")

q("u1205-033", C, "l", "188", "Qual è il nome sistematico del saccarosio?", [
  "β-D-glucopiranosil-(1→2)-α-D-fruttofuranoside",
  "α-D-glucopiranosil-(1→2)-β-D-fruttofuranoside",
  "α-D-glucopiranosil-(1→4)-β-D-fruttopiranoside",
  "β-D-fruttofuranosil-(2→4)-α-D-glucopiranosio",
  "α-D-glucopiranosil-(1→1)-α-D-glucopiranoside",
  ], 1,
  "Il C1 dell'α-glucosio è legato al C2 del β-fruttosio: entrambi i carboni anomerici sono impegnati, da cui il suffisso «-oside» (nessuna estremità riducente). Il nome completo non è nelle sbobine (Lehninger); l'ultima opzione è il trealosio.")

q("u1205-034", C, "h", "186, 188", "Una soluzione di saccarosio non riduce il reattivo di Fehling; dopo idrolisi acida la reazione diventa positiva. Perché?", [
  "L'acido ossida il saccarosio ad acido gluconico, che poi riduce il rame",
  "L'idrolisi converte il fruttosio in galattosio, l'unico zucchero riducente",
  "L'acido trasforma il legame α(1→2) in β(1→4), lasciando libero un C1",
  "L'idrolisi forma maltosio, il cui legame glicosidico riduce il Cu²⁺",
  "Libera glucosio e fruttosio, con i carboni anomerici di nuovo liberi",
  ], 4,
  "Nel saccarosio C1 del glucosio e C2 del fruttosio sono impegnati nel legame e non sono ossidabili; rotto il legame glicosidico, i monosaccaridi liberi riducono il Cu²⁺ a Cu⁺.")

# ── Glicoproteine (pp. 192–194) ──────────────────────────────────────────
C = "d9-glicoproteine"

q("u1205-035", C, "f", "194", "Dove si trova di solito l'acido sialico nelle catene oligosaccaridiche delle glicoproteine?", [
  "All'estremità delle ramificazioni, nelle regioni più esposte",
  "Alla base della catena, legato direttamente all'asparagina della proteina",
  "Nel punto di ramificazione, legato con un legame α(1→6)",
  "Sul dolicolo fosfato, prima del trasferimento in blocco",
  "Solo nelle O-glicosilazioni, legato alla serina",
  ], 0,
  "L'acido sialico sta all'estremità delle ramificazioni: per questo gli enzimi della parete dei vasi possono rimuoverlo in sequenza, regolando la vita media delle proteine circolanti.")

q("u1205-036", C, "l", "192", "Secondo la sbobina, entro quale intervallo varia la percentuale di carboidrati nelle glicoproteine?", [
  "95–99%",
  "0,1–1%",
  "1–70%",
  "20–30%",
  "Sempre oltre il 50%",
  ], 2,
  "Nelle glicoproteine prevale la componente proteica, con l'1–70% di carboidrati; nei proteoglicani, al contrario, i glicosamminoglicani sono circa il 95% della massa.")

q("u1205-037", C, "a", "194", "Quando gli enzimi della parete dei vasi rimuovono l'acido sialico da una glicoproteina plasmatica, che cosa riconosce il recettore epatico?", [
  "Il mannosio 6-fosfato, lo stesso segnale delle idrolasi lisosomiali",
  "Il dolicolo fosfato rimasto legato all'asparagina della proteina",
  "La catena polipeptidica, che senza zuccheri si denatura subito",
  "Gli zuccheri sottostanti ora esposti, in particolare il galattosio",
  "L'acido sialico libero, che si lega al recettore insieme alla proteina",
  ], 3,
  "La sbobina dice che l'asialoproteina «espone le tre molecole sottostanti», che i recettori epatici riconoscono per rimuoverla. Che il residuo chiave sia il galattosio, legato dal recettore delle asialoglicoproteine, non è nelle sbobine (Lehninger).")

# ── Steroidi e derivati del colesterolo (pp. 207–208) ────────────────────
C = "d10-steroidi"

q("u1205-038", C, "m", "208", "Che cosa distingue il taurocolato dal colato?", [
  "È esterificato con un acido grasso sull'OH in C3",
  "È coniugato con la taurina tramite un legame ammidico",
  "Ha un anello in più nel nucleo steroideo",
  "Ha perso tutta la catena laterale in C17",
  "È coniugato con la glicina tramite un legame di tipo estere",
  ], 1,
  "La sbobina cita colico e taurocolico come sali biliari; il taurocolato è l'acido colico coniugato con la taurina (il glicocolato con la glicina), con legame ammidico. La coniugazione non è nelle sbobine (Lehninger).")

q("u1205-039", C, "h", "207–208", "Un farmaco blocca la sintesi dello squalene. Quale di queste molecole NON ne risente direttamente?", [
  "Il colesterolo",
  "Il cortisolo",
  "L'acido colico",
  "La vitamina D3 prodotta nella pelle",
  "Il coenzima Q",
  ], 4,
  "Dallo squalene deriva il colesterolo e da questo ormoni steroidei, sali biliari e vitamina D. Il coenzima Q è un terpene ma non deriva dallo squalene: la sua catena isoprenica si forma prima (non è nelle sbobine, Lehninger).")

# ── Vitamine A e D (pp. 217–219) ─────────────────────────────────────────
C = "d11-vitad"

q("u1205-040", C, "f", "218", "Come si chiama il prodotto dell'idrossilazione epatica della vitamina D3 in C25?", [
  "Calcidiolo",
  "Calcitriolo",
  "Ergocalciferolo",
  "7-deidrocolesterolo",
  "Colecalciferolo",
  ], 0,
  "Il colecalciferolo viene idrossilato in C25 nel fegato a calcidiolo, che si accumula nel fegato o va al rene per l'idrossilazione in C1. Il nome calcitriolo della forma attiva non è nelle sbobine.")

q("u1205-041", C, "a", "218", "Perché chi vive a latitudini nordiche e si espone poco al sole rischia una carenza di vitamina D3?", [
  "Il sole serve all'idrossilazione in C25 che avviene nel fegato",
  "Senza sole il rene non idrossila il calcidiolo in posizione C1",
  "Nella pelle la luce solare apre l'anello B del 7-deidrocolesterolo",
  "La luce solare libera la vitamina D3 dalla retinol binding protein",
  "Il sole trasforma l'ergocalciferolo dei vegetali in colecalciferolo",
  ], 2,
  "Nella pelle la luce solare rompe il legame tra C9 e C10 del 7-deidrocolesterolo (con un doppio legame sul C19): senza questa tappa non si forma il colecalciferolo. Le due idrossilazioni successive non richiedono luce.")

q("u1205-042", C, "m", "219", "Su quali organi agisce la vitamina D attiva per aumentare la calcemia, secondo la sbobina?", [
  "Fegato (rilascio di Ca²⁺ dai depositi) e milza (distruzione degli eritrociti)",
  "Paratiroidi (secrezione di paratormone) e pancreas (secrezione di insulina)",
  "Rene (escrezione di Ca²⁺) e osso (deposito di idrossiapatite)",
  "Intestino (assorbimento di Ca²⁺ e fosfato) e rene (riassorbimento di Ca²⁺)",
  "Intestino (escrezione di fosfato) e muscolo (captazione di Ca²⁺)",
  ], 3,
  "In sinergia con il paratormone, la vitamina D favorisce l'assorbimento intestinale di calcio e fosfato e il riassorbimento renale di calcio, aumentando la calcemia.")

q("u1205-043", C, "h", "218", "Un paziente con insufficienza renale cronica ha calcidiolo normale ma ipocalcemia. Quale passaggio è compromesso?", [
  "L'idrossilazione in C25 nel fegato, che produce il calcidiolo",
  "L'idrossilazione in C1 nel rene, che produce la forma attiva",
  "La rottura del legame C9–C10 del 7-deidrocolesterolo nella pelle",
  "L'assorbimento intestinale della vitamina D sotto forma di estere",
  "Il trasporto della vitamina D da parte della retinol binding protein",
  ], 1,
  "Il calcidiolo normale indica che pelle e fegato funzionano; manca l'idrossilazione renale in C1, quindi la forma attiva non aumenta l'assorbimento intestinale né il riassorbimento renale di calcio.")

q("u1205-044", C, "a", "217, 219–220", "Un paziente con ostruzione cronica delle vie biliari ha grassi nelle feci. Per quali vitamine è più a rischio di carenza?", [
  "B1, B6 e B12, che si assorbono con i sali biliari",
  "Solo la C, perché la bile la protegge dall'ossidazione",
  "Solo la K, perché è l'unica sintetizzata dal fegato",
  "Nessuna: le vitamine si assorbono senza l'aiuto della bile",
  "A, D, E e K, che si assorbono insieme ai grassi",
  ], 4,
  "Senza sali biliari i grassi non vengono emulsionati né digeriti, e con essi si assorbono male le vitamine liposolubili (K, A, D, E). Le idrosolubili seguono altre vie.")

# ── Digestione dei grassi (pp. 219–221) ──────────────────────────────────
C = "d12-digestione"

q("u1205-045", C, "f", "220", "Quale legame dei trigliceridi scinde la lipasi pancreatica?", [
  "Il legame estere tra glicerolo e acidi grassi",
  "Il legame etere sul C1 del glicerolo",
  "Il legame fosfodiestere della testa polare",
  "Il legame ammidico tra sfingosina e acido grasso",
  "Il doppio legame cis della catena dell'acido grasso",
  ], 0,
  "I sali biliari formano micelle che permettono alla lipasi pancreatica di scindere i legami estere dei trigliceridi, liberando acidi grassi.")

q("u1205-046", C, "h", "220", "Nel lume intestinale viene introdotto un chelante che sequestra gli ioni Ca²⁺. Che effetto ti aspetti sulla digestione dei grassi?", [
  "Aumenta, perché il calcio inibisce la lipasi e ne riduce l'attività",
  "Nessuno, perché la lipasi si attiva solo all'interfaccia olio-acqua",
  "Si riduce, perché la lipasi pancreatica è un enzima Ca²⁺-dipendente",
  "Si riduce, perché senza calcio i chilomicroni non vengono assemblati",
  "Aumenta, perché senza calcio i trigliceridi diventano più solubili",
  ], 2,
  "La sbobina descrive la lipasi pancreatica come enzima Ca²⁺-dipendente che si attiva all'interfaccia olio-acqua: le due caratteristiche coesistono, e senza calcio l'idrolisi dei trigliceridi cala.")

q("u1205-047", C, "a", "219–220", "Dopo un pasto ricco di grassi il plasma può apparire lattescente per qualche ora. Che cosa lo rende torbido?", [
  "Le HDL, che portano al fegato il colesterolo dei tessuti periferici",
  "L'albumina, che lega gli acidi grassi liberati dal tessuto adiposo",
  "I sali biliari, che dall'intestino passano nel sangue come micelle",
  "I chilomicroni, lipoproteine intestinali ricche di trigliceridi",
  "Le LDL, prodotte dal fegato subito dopo l'assorbimento dei grassi",
  ], 3,
  "I grassi assorbiti dall'intestino viaggiano nei chilomicroni, le lipoproteine più grandi e a densità più bassa, che diffondono la luce. La lattescenza postprandiale non è nelle sbobine (Lehninger).")

# ── Topologia del DNA (pp. 231–233, 238) ─────────────────────────────────
C = "d13-topologia"

q("u1205-048", C, "f", "233", "In che ordine si compatta il DNA secondo la sbobina?", [
  "Doppia elica → solenoide → nucleosomi a collana di perle → anse → cromosoma metafasico",
  "Doppia elica → nucleosomi a collana di perle → solenoide → anse → cromosoma metafasico",
  "Nucleosomi → doppia elica → anse → solenoide → cromosoma metafasico",
  "Doppia elica → anse → cromosoma metafasico → nucleosomi → solenoide",
  "Solenoide → doppia elica → nucleosomi → cromosoma metafasico → anse",
  ], 1,
  "Il DNA si avvolge intorno agli ottameri istonici (collana di perle), che si organizzano in un solenoide, poi in anse, fino al massimo compattamento del cromosoma metafasico.")

q("u1205-049", C, "m", "232", "Che segno ha di solito la densità di superavvolgimento (σ) del DNA isolato dalle cellule?", [
  "Positivo, intorno a +0,06: il DNA è leggermente sovravvolto",
  "Zero: nelle cellule il DNA è sempre completamente rilassato",
  "Negativo, intorno a −0,6: il DNA è quasi del tutto despiralizzato",
  "Positivo, intorno a +1: a ogni giro d'elica c'è un superavvolgimento",
  "Negativo, intorno a −0,06: il DNA è leggermente sottoavvolto",
  ], 4,
  "Il DNA cellulare è sottoavvolto del 5–7% circa (σ ≈ −0,05/−0,07); il valore non è nelle sbobine (Lehninger), ma è coerente con il ruolo dei superavvolgimenti negativi, che facilitano l'apertura dell'elica.")

q("u1205-050", C, "a", "231, 238", "Perché durante la duplicazione serve una topoisomerasi che agisca davanti alla forcella?", [
  "Lo srotolamento crea superavvolgimenti positivi davanti alla forcella",
  "La topoisomerasi sintetizza i primer a RNA necessari per avviare la sintesi",
  "L'elicasi introduce superavvolgimenti negativi che bloccano la polimerasi",
  "La topoisomerasi unisce i frammenti di Okazaki del filamento in ritardo",
  "Impedisce ai filamenti separati di riappaiarsi, come fanno le proteine SSB",
  ], 0,
  "Separando i filamenti, l'elicasi toglie giri d'elica nel tratto aperto e li accumula a valle come superavvolgimenti positivi, che la topoisomerasi rimuove. Primer, legatura dei frammenti di Okazaki e protezione del singolo filamento spettano a primasi, ligasi e SSB.",
  note="Sbobina di Biochimica I, p. 238: c'è scritto «Le DNA polimerasi catalizzano la rottura di uno (enzimi di tipo I) o di due (enzimi di tipo II) legami fosfodiesterici»; la versione corretta è «le DNA topoisomerasi» (Lehninger).")

q("u1205-051", C, "h", "231", "Una proteina si lega a un plasmide circolare chiuso e srotola un breve tratto di doppia elica, senza tagliare il DNA. Che cosa succede?", [
  "Lk diminuisce, perché si riduce il numero di giri della doppia elica",
  "Lk aumenta, perché si formano nuovi superavvolgimenti positivi",
  "Lk resta costante: Tw diminuisce e Wr aumenta di altrettanto",
  "Tw e Wr diminuiscono entrambi, e con loro anche Lk",
  "Lk resta costante, ma solo se interviene subito una topoisomerasi",
  ], 2,
  "Lk = Tw + Wr e in un DNA circolare chiuso Lk può cambiare solo tagliando un filamento: se Tw cala, Wr compensa. Il fatto che Lk sia invariante senza tagli non è detto esplicitamente nelle sbobine (Lehninger).")

q("u1205-052", C, "l", "232", "Come si chiama la topoisomerasi di tipo II batterica che introduce superavvolgimenti negativi consumando ATP?", [
  "Elicasi DnaB",
  "DNA primasi",
  "Proteina DnaA",
  "DNA girasi",
  "DNA ligasi",
  ], 3,
  "La DNA girasi è la topoisomerasi di tipo II di E. coli; il nome non è nelle sbobine (Lehninger). Le topoisomerasi di tipo I invece rilassano il DNA senza ATP.",
  note="Sbobina di Biochimica I, p. 232: attribuisce a tutte le DNA topoisomerasi l'introduzione di superavvolgimenti negativi con consumo di ATP; la versione corretta è che questo vale per la girasi (tipo II), mentre le topoisomerasi di tipo I rilassano il DNA senza ATP (Lehninger).")

q("u1205-053", C, "h", "232, 238", "Un antibiotico chinolonico inibisce la DNA girasi di E. coli. Perché la duplicazione si blocca?", [
  "Senza girasi il batterio non può sintetizzare i primer a RNA",
  "Davanti alla forcella si accumulano superavvolgimenti positivi",
  "La girasi è la DNA polimerasi principale e la più processiva del batterio",
  "Senza girasi i frammenti di Okazaki non vengono uniti tra loro",
  "La girasi riconosce oriC e apre le sequenze ricche in A=T",
  ], 1,
  "Senza la girasi i superavvolgimenti positivi generati dallo srotolamento non vengono rimossi e la forcella si ferma. I chinoloni non sono nelle sbobine (Lehninger); oriC è riconosciuta da DnaA.")

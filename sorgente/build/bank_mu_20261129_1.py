"""Giro 2026-11-29, blocco 1 – Biochimica II pp. 79–108 (ciclo di Krebs, catena respiratoria,
ATP sintasi: fatti non ancora coperti) e Biochimica I pp. 21–60 (proteine fibrose, collagene,
struttura terziaria, folding, chaperoni)."""
from bank_common import q

BI, BII = "Biochimica I", "Biochimica II"

# ── Biochimica II: ciclo di Krebs (p. 79–89) ───────────────────────────────
C = "m3-krebs"

q("u1129-001", C, "m", "87–88", "Nella piruvato carbossilasi, quale ruolo ha la biotina legata a una lisina dell'enzima?", [
  "Porta il carbossile attivato dal sito che usa ATP e bicarbonato al sito dove sta il piruvato",
  "Accetta gli elettroni del piruvato nel primo sito e li cede al NAD⁺ nel secondo sito",
  "Lega il piruvato nel primo sito e lo decarbossila, liberando CO₂ nel secondo sito",
  "Trasporta l'acetile dal piruvato al coenzima A, passando dal primo dominio al secondo dominio",
  "Fosforila il piruvato con l'ATP nel primo sito, formando fosfoenolpiruvato nel secondo",
  ], 0,
  "Nel dominio A l'ATP attiva il bicarbonato (carbossifosfato) e la CO₂ si lega alla biotina (carbossibiotina); il braccio biotinil-lisina si sposta nel dominio B e cede il carbossile al piruvato, che diventa ossalacetato. È un braccio mobile come il lipoato della PDH.",
  src=BII)

q("u1129-002", C, "m", "81", "Perché l'aconitasi viene definita una «moonlighting protein»?", [
  "Oltre a trasformare il citrato in isocitrato, fa da sensore del ferro e regola l'espressione genica",
  "Catalizza due reazioni consecutive del ciclo di Krebs usando sempre lo stesso sito attivo con il ferro",
  "Si trova sia nella matrice sia nella membrana interna, dove fa parte del complesso II",
  "A seconda del ferro disponibile cambia substrato e passa dal citrato al succinato del ciclo",
  "Funziona con NAD⁺ nel mitocondrio e con NADP⁺ nel citosol, come l'isocitrato deidrogenasi",
  ], 0,
  "Moonlighting = proteina con due funzioni. Senza ferro il centro 4Fe-4S si smonta: secondo la sbobina l'aconitasi mitocondriale lega il DNA mitocondriale, e l'isoforma citosolica regola gli mRNA del recettore della transferrina e della ferritina. Disidratazione e reidratazione sono le due tappe di un'unica reazione.",
  src=BII)

q("u1129-003", C, "l", "81", "Quale coenzima usa l'isocitrato deidrogenasi del ciclo di Krebs e quale la sua isoforma citosolica?", [
  "NAD⁺ quella mitocondriale, NADP⁺ quella citosolica",
  "NADP⁺ quella mitocondriale, NAD⁺ quella citosolica",
  "FAD quella mitocondriale, NAD⁺ quella citosolica",
  "NAD⁺ entrambe, ma con affinità diverse per l'isocitrato",
  "NADP⁺ entrambe, perché producono potere riducente",
  ], 0,
  "L'enzima del ciclo, nella matrice, usa NAD⁺; l'isoforma citosolica usa NADP⁺ (il NADP differisce dal NAD per il fosfato sul 2' del ribosio) e fornisce NADPH.",
  src=BII)

q("u1129-004", C, "l", "83", "Il deficit di quale enzima del ciclo di Krebs viene associato nella sbobina a una predisposizione ai tumori?", [
  "Succinato deidrogenasi",
  "Citrato sintasi",
  "Aconitasi",
  "Succinil-CoA sintetasi",
  "Citrato liasi",
  ], 0,
  "La sbobina cita la carenza di succinato deidrogenasi (complesso II) come fattore predisponente ai tumori, senza spiegarne il motivo. Non è nelle sbobine, ma anche i difetti della fumarasi hanno lo stesso effetto (Lehninger), per questo non compare tra le opzioni.",
  src=BII)

q("u1129-005", C, "a", "85", "Perché in America Latina, dove il mais era l'alimento base, la pellagra era rara?", [
  "Il mais veniva trattato con la calce, che rende disponibile la niacina",
  "Il mais veniva fermentato a lungo, e i lieviti producevano molta tiamina",
  "Il mais veniva mangiato con il riso integrale, ricco di riboflavina",
  "Il mais veniva tostato, e il calore distruggeva gli antivitaminici",
  "Il mais locale conteneva biotina libera al posto della niacina legata",
  ], 0,
  "La pellagra è la carenza di niacina (B3, vitamina PP): nel mais la niacina non è disponibile. La nixtamalizzazione, il trattamento del mais con calce, la libera; per questo in Veneto, dove si mangiava polenta, la pellagra era endemica e in America Latina no.",
  src=BII)

# ── Biochimica II: catena respiratoria (p. 90–99) ──────────────────────────
C = "m3-catena"

q("u1129-006", C, "m", "90–91", "Secondo il bilancio della sbobina, quanti ATP si ottengono dall'ossidazione completa di un glucosio?", [
  "32: 28 dalla fosforilazione ossidativa, 2 dalla glicolisi e 2 dal ciclo di Krebs",
  "38: 34 dalla fosforilazione ossidativa, 2 dalla glicolisi e 2 dal ciclo di Krebs",
  "36: 32 dalla fosforilazione ossidativa, 2 dalla glicolisi e 2 dal ciclo di Krebs",
  "30: 26 dalla fosforilazione ossidativa, 2 dalla glicolisi e 2 dal ciclo di Krebs",
  "32: 30 dalla fosforilazione ossidativa e 2 dalla glicolisi, nessuno dal ciclo",
  ], 0,
  "10 NADH × 2,5 = 25 e 2 FADH₂ × 1,5 = 3, cioè 28 ATP dalla fosforilazione ossidativa, più 2 della glicolisi e 2 del ciclo (GTP convertito in ATP dalla nucleoside difosfato chinasi). Il Lehninger dà 30–32 a seconda della navetta usata per il NADH citosolico.",
  src=BII)

q("u1129-007", C, "f", "93", "Quanti protoni pompa il complesso I per ogni NADH ossidato, e in quale direzione?", [
  "4, dalla matrice allo spazio intermembrana",
  "4, dallo spazio intermembrana alla matrice",
  "2, dalla matrice allo spazio intermembrana",
  "10, dalla matrice allo spazio intermembrana",
  "Nessuno: pompano solo i complessi III e IV",
  ], 0,
  "Il complesso I è una pompa protonica vettoriale: per ogni coppia di elettroni ceduta al coenzima Q sposta 4 H⁺ dal lato N (matrice) al lato P (spazio intermembrana), iperpolarizzando la membrana interna.",
  src=BII)

q("u1129-008", C, "a", "93", "Nel complesso I il NADH cede due elettroni insieme, ma i centri Fe-S ne trasportano uno alla volta. Che cosa lo rende possibile?", [
  "L'FMN, che può esistere anche come semichinone ridotto di un solo elettrone",
  "Il NADH, che cede prima un elettrone e poi l'altro a due centri Fe-S diversi",
  "I centri Fe-S, che accettano due elettroni ciascuno passando da Fe³⁺ a Fe¹⁺",
  "Il coenzima Q, che entra nel complesso e accetta subito il primo elettrone",
  "Il citocromo c1 interno al complesso, che trattiene il secondo elettrone",
  ], 0,
  "Il NADH cede uno ione idruro (2 e⁻) all'FMN; l'FMN, come il FAD, può passare per la forma semichinonica e quindi cedere gli elettroni uno per volta ai centri Fe-S (Fe³⁺/Fe²⁺), fino al Q che ne raccoglie due.",
  src=BII)

q("u1129-009", C, "l", "97", "Come si avvicinano il citocromo c e il citocromo c1 per scambiarsi l'elettrone?", [
  "Con ponti salini tra una corona di lisine attorno all'eme e residui del c1",
  "Con un ponte disolfuro temporaneo tra due cisteine vicine ai due gruppi eme",
  "Con il coenzima Q, che si inserisce tra i due e fa da ponte idrofobico tra i gruppi eme",
  "Con un legame covalente tra i gruppi vinilici dei due gruppi eme",
  "Con interazioni idrofobiche tra le code isopreniche dei due eme",
  ], 0,
  "Le lisine che circondano la tasca dell'eme del citocromo c non si lasciano marcare quando è legato al c1: formano legami salini con residui complementari del c1, che tengono i due eme vicinissimi.",
  src=BII)

q("u1129-010", C, "h", "104", "In mitocondri che ossidano malato (quindi NADH) si aggiunge rotenone. In che stato saranno i trasportatori?", [
  "NADH ridotto; coenzima Q, citocromo c e complesso IV ossidati",
  "NADH ossidato; coenzima Q, citocromo c e complesso IV ridotti",
  "NADH e coenzima Q ridotti; citocromo c e complesso IV ossidati",
  "Tutti ridotti, dal NADH fino al complesso IV compreso",
  "Tutti ossidati, dal NADH fino al complesso IV compreso",
  ], 0,
  "Il rotenone blocca il complesso I: il NADH non si riossida e resta ridotto, mentre tutto ciò che sta a valle cede i suoi elettroni all'O₂ e resta ossidato. La terza opzione è il quadro dell'antimicina A (blocco del complesso III).",
  src=BII)

q("u1129-011", C, "h", "104", "Mitocondri bloccati con rotenone non consumano più O₂. Se aggiungi succinato, che cosa succede?", [
  "La respirazione riparte: gli elettroni entrano dal complesso II nel Q, a valle del blocco",
  "Non succede nulla: il succinato deve prima formare NADH, che resta bloccato al complesso I",
  "La respirazione riparte, ma senza pompare protoni perché il complesso III resta spento dal rotenone",
  "Riparte solo la glicolisi: il succinato viene trasformato in piruvato nel citosol",
  "Il consumo di O₂ aumenta, ma il rotenone viene spiazzato dal complesso I",
  ], 0,
  "Il rotenone blocca solo il complesso I. La succinato deidrogenasi (complesso II) passa gli elettroni del FADH₂ direttamente al coenzima Q; da lì procedono ai complessi III e IV, che pompano protoni. Ragionamento non esplicito nelle sbobine, basato sulla sequenza dei trasportatori (p. 95, 104).",
  src=BII)

# ── Biochimica II: ATP sintasi (p. 100–107) ────────────────────────────────
C = "m3-atpsintasi"

q("u1129-012", C, "f", "100", "Quale condizione è indispensabile perché il mitocondrio sintetizzi ATP secondo l'ipotesi di Mitchell?", [
  "Una membrana interna integra e impermeabile ai protoni",
  "Una membrana esterna integra e impermeabile ai protoni",
  "Una membrana interna permeabile ai protoni e all'ATP",
  "Un'alta concentrazione di protoni nella matrice",
  "Il contatto diretto tra complesso IV e ATP sintasi",
  ], 0,
  "Mitchell dimostrò che l'ATP si forma solo se la membrana interna è intatta e impermeabile agli ioni H⁺: altrimenti il gradiente elettrochimico creato dalla catena si scarica. I protoni si accumulano fuori dalla matrice, non dentro.",
  src=BII)

q("u1129-013", C, "l", "102", "Come è stata dimostrata la rotazione delle subunità dell'ATP sintasi?", [
  "Legando al rotore un filamento di actina fluorescente e osservandolo girare quando l'ATP veniva idrolizzato",
  "Marcando l'ATP con fosforo radioattivo e seguendo il fosfato che passava da una subunità β alla successiva",
  "Bloccando lo statore con l'oligomicina e misurando la corrente di protoni attraverso la membrana interna",
  "Cristallizzando l'enzima nelle conformazioni O, L e T e confrontando la posizione delle tre β",
  "Misurando la fluorescenza del NADH mentre i protoni rientravano nella matrice mitocondriale",
  ], 0,
  "All'enzima, ancorato a un supporto, fu legato con un sistema biotina-avidina un filamento di actina fluorescente: idrolizzando ATP il filamento compiva giri completi, quindi la parte centrale ruota davvero. Non è nelle sbobine, ma nell'esperimento originale il filamento era legato alla subunità γ (Lehninger).",
  src=BII)

q("u1129-014", C, "l", "104", "Che cos'è l'ATP sintasoma?", [
  "Il complesso di ATP sintasi, ATP/ADP traslocasi e trasportatore del fosfato",
  "Il complesso di ATP sintasi con i complessi I, III e IV della catena",
  "Il dimero di ATP sintasi che dà la curvatura alle creste mitocondriali",
  "Il complesso di ATP sintasi, termogenina e carnitina-acilcarnitina traslocasi",
  "L'insieme delle subunità α₃β₃ con la subunità γ al centro",
  ], 0,
  "Si pensa che ATP sintasi, ATP/ADP traslocasi e traslocatore del fosfato formino un unico complesso di membrana: così l'ATP appena prodotto viene subito portato fuori e ADP e fosfato arrivano direttamente all'enzima.",
  src=BII)

q("u1129-015", C, "m", "104", "Come entra il fosfato inorganico nella matrice mitocondriale?", [
  "In simporto con un H⁺, sfruttando il gradiente protonico",
  "In antiporto con l'ATP, sfruttando il potenziale di membrana",
  "Per diffusione, perché la membrana interna è permeabile agli ioni",
  "Insieme all'ADP, già legato a esso come complesso ADP-fosfato",
  "Con una pompa che idrolizza ATP e lo spinge contro gradiente",
  ], 0,
  "Il fosfato entra insieme a un protone (o, il che è equivalente, in cambio di un OH⁻). Il gradiente elettrochimico serve quindi a tre cose: sintesi di ATP, uscita dell'ATP con la traslocasi e ingresso del fosfato.",
  src=BII)

# ── Biochimica I: proteine fibrose (p. 33–37) ──────────────────────────────
C = "d3-collagene"

q("u1129-016", C, "f", "35", "Quali residui abbondano nella fibroina della seta, permettendo foglietti β molto compatti?", [
  "Alanina e glicina",
  "Prolina e idrossiprolina",
  "Cisteina e metionina",
  "Lisina e arginina",
  "Triptofano e tirosina",
  ], 0,
  "La fibroina è quasi tutta in conformazione β; le catene laterali piccole di Ala e Gly permettono di impaccare strettamente i foglietti, stabilizzati da molti legami a idrogeno.",
  src=BI)

q("u1129-017", C, "m", "35", "Perché la seta non si può allungare ma resta flessibile?", [
  "La fibroina è già tutta in conformazione β distesa, e i foglietti sono tenuti insieme da interazioni deboli",
  "La fibroina è un'α-elica superavvolta, e le catene sono tenute insieme da numerosissimi ponti disolfuro",
  "La fibroina è una tripla elica sinistrorsa, e la flessibilità viene dalle idrossiproline delle catene",
  "La fibroina è in α-elica, e le grosse catene laterali di triptofano impediscono ogni ulteriore stiramento",
  "La fibroina forma legami crociati di allisina, e l'acqua legata tra i foglietti la rende flessibile",
  ], 0,
  "La conformazione β è già completamente estesa, quindi non c'è margine per allungarla; i foglietti però sono uniti solo da interazioni deboli e possono scorrere, per questo la fibra è flessibile.",
  src=BI)

q("u1129-018", C, "a", "35", "Nell'α-cheratina si ripete un'unità di sette residui (a b c d e f g). Che ruolo hanno le posizioni a e d?", [
  "Sono idrofobiche e formano una faccia apolare con cui due eliche si avvolgono l'una sull'altra",
  "Sono cisteine che formano i ponti disolfuro covalenti tra due eliche vicine dello stesso filamento",
  "Sono glicine che, essendo molto piccole, permettono alle due eliche di stare vicinissime al centro",
  "Sono cariche e formano ponti salini con l'acqua sulla superficie esterna dell'elica",
  "Sono proline che interrompono l'elica a ogni giro, permettendo il superavvolgimento",
  ], 0,
  "Poiché nell'elica dell'α-cheratina i residui a e d cadono sullo stesso lato, ogni elica ha una striscia apolare; due eliche si affiancano con queste strisce (interazioni idrofobiche) formando il coiled coil.",
  src=BI)

q("u1129-019", C, "a", "35–36", "Quale abbinamento sul senso di avvolgimento è corretto?", [
  "α-cheratina: eliche destrorse in una superelica sinistrorsa; collagene: eliche sinistrorse in una superelica destrorsa",
  "α-cheratina: eliche sinistrorse in una superelica destrorsa; collagene: eliche destrorse in una superelica sinistrorsa",
  "α-cheratina: eliche destrorse in una superelica destrorsa; collagene: eliche sinistrorse in una superelica sinistrorsa",
  "α-cheratina: eliche sinistrorse in una superelica sinistrorsa; collagene: eliche destrorse in una superelica destrorsa",
  "α-cheratina: eliche destrorse in una superelica sinistrorsa; collagene: eliche destrorse in una superelica sinistrorsa",
  ], 0,
  "Le α-eliche delle cheratine sono destrorse e si avvolgono tra loro in senso sinistrorso (coiled coil). Le catene α del collagene hanno un'elica sinistrorsa propria, con circa 3 residui per giro, e le tre si avvolgono in una superelica destrorsa.",
  src=BI)

q("u1129-020", C, "m", "36", "Su che cosa si basa la permanente dei capelli?", [
  "Si riducono i ponti disolfuro della cheratina e se ne formano di nuovi con un ossidante",
  "Si idrolizzano i legami peptidici della cheratina e poi si risaldano con il calore del phon",
  "Si rompono i legami a idrogeno della tripla elica della cheratina con l'urea molto concentrata",
  "Si formano nuovi legami crociati di allisina grazie alla lisil ossidasi",
  "Si denatura la cheratina con il calore e la si lascia ripiegare da sola",
  ], 0,
  "L'α-cheratina è ricca di cisteina (circa 14%) con ponti disolfuro. Un riducente li apre, i capelli vengono messi in forma e un ossidante forma nuovi ponti tra cisteine che ora sono vicine in posizioni diverse.",
  src=BI)

q("u1129-021", C, "m", "40", "Oltre all'idrossilazione del collagene, in quale di queste biosintesi serve la vitamina C?", [
  "Della noradrenalina e della carnitina",
  "Dell'eme e della bilirubina",
  "Del glicogeno e dell'amido",
  "Dei nucleotidi purinici e pirimidinici",
  "Dei corpi chetonici e dell'acetone",
  ], 0,
  "La sbobina cita, tra gli altri ruoli dell'acido ascorbico, la biosintesi della noradrenalina (un'ossidazione), della carnitina e l'amidazione dell'estremità C-terminale di ormoni come l'ossitocina.",
  src=BI)

q("u1129-022", C, "m", "39", "Perché l'uomo deve assumere la vitamina C con la dieta?", [
  "Gli manca l'ultimo enzima della via che la produce a partire dal glucosio",
  "Non assorbe nell'intestino il glucuronato da cui la vitamina si forma",
  "La sintetizza, ma la flora intestinale la distrugge prima che venga assorbita",
  "La produce solo il fegato fetale, che perde l'enzima subito dopo la nascita",
  "La sintetizza dal triptofano, ma in quantità troppo basse per il fabbisogno",
  ], 0,
  "Molti animali e vegetali la sintetizzano dal glucosio; uomo, primati e pipistrelli non hanno l'enzima dell'ultima tappa. Non è nelle sbobine, ma l'enzima è la L-gulono-γ-lattone ossidasi (Lehninger).",
  note="Sbobina di Biochimica I, p. 39: parla di «quinta tappa» mancante; più precisamente manca l'ultima tappa della via, catalizzata dalla L-gulono-γ-lattone ossidasi.",
  src=BI)

q("u1129-023", C, "l", "39", "Che cosa succede all'acido deidroascorbico se il suo anello lattonico viene idratato?", [
  "Diventa inattivo e non può più essere ridotto ad acido ascorbico",
  "Torna acido ascorbico da solo, senza bisogno di accettare elettroni",
  "Diventa un ossidante più forte e riossida il ferro della prolil idrossilasi",
  "Diventa la forma di deposito, che il fegato riattiva quando serve",
  "Si lega alla prolina e la idrossila al posto della prolil idrossilasi",
  ], 0,
  "L'ossidazione ascorbico ⇄ deidroascorbico (perdita di 2 elettroni) è reversibile e la cellula può ridurre di nuovo il deidroascorbico. Se però l'anello viene idratato, la molecola perde la funzione in modo irreversibile.",
  src=BI)

# ── Biochimica I: legame peptidico e strutture secondarie (p. 27–31) ───────
q("u1129-024", "d2-peptidico", "l", "27", "Quanto è lungo il legame peptidico C–N e che cosa indica questo valore?", [
  "Circa 1,33 Å, intermedio tra legame singolo e legame doppio",
  "Circa 1,47 Å, come un normale legame singolo carbonio-azoto",
  "Circa 1,23 Å, come il doppio legame carbonio-ossigeno",
  "Circa 1,54 Å, come un legame singolo carbonio-carbonio",
  "Circa 1,00 Å, come un legame azoto-idrogeno",
  ], 0,
  "Per la risonanza il legame C–N peptidico ha parziale carattere di doppio legame: è più corto di un singolo e più lungo di un doppio, planare e non ruota. La forma cis è meno stabile della trans di circa 2 kcal/mol.",
  src=BI)

q("u1129-025", "d3-secondaria", "a", "31", "In un ripiegamento β, perché la prolina si trova spesso in posizione i+1 e la glicina in i+2?", [
  "La prolina forma facilmente anche legami peptidici cis; la glicina, senza catena laterale, è molto flessibile",
  "La prolina ha un NH libero che stabilizza la curva; la glicina ha una catena laterale che fa un ponte idrogeno",
  "La prolina è carica e attira l'acqua all'esterno; la glicina è idrofobica e si nasconde nel nucleo",
  "La prolina forma un ponte disolfuro con il residuo i+3; la glicina fornisce il carbonile del legame",
  "La prolina è la più piccola e sta all'interno; la glicina è rigida e blocca la curva a 180°",
  ], 0,
  "Nel ripiegamento β la catena cambia direzione di 180° in 4 residui, con un legame a H tra C=O di i e N–H di i+3. La prolina può stare in configurazione cis, che piega la catena; la glicina, minuscola e flessibile, accetta angoli φ e ψ insoliti. La prolina non ha H sull'azoto.",
  src=BI)

# ── Biochimica I: collagene (p. 41–45) ─────────────────────────────────────
C = "d3-collagene"

q("u1129-026", C, "f", "41", "Quali di queste cellule producono collagene?", [
  "Fibroblasti, osteoblasti, condroblasti e odontoblasti",
  "Fibroblasti, osteoclasti, eritrociti e piastrine",
  "Epatociti, adipociti, osteoclasti e cellule di Kupffer",
  "Linfociti, macrofagi, neutrofili e fibroblasti",
  "Cheratinociti, melanociti, osteoclasti e neuroni",
  ], 0,
  "Il collagene è sintetizzato dalle cellule del connettivo: fibroblasti, osteoblasti, condroblasti e odontoblasti. Gli osteoclasti invece riassorbono l'osso.",
  src=BI)

q("u1129-027", C, "f", "41", "Quale enzima rimuove i domini globulari N- e C-terminali del procollagene?", [
  "La procollagene peptidasi",
  "La prolil idrossilasi",
  "La lisil ossidasi",
  "La collagenasi della matrice",
  "La gelatinasi",
  ], 0,
  "Dopo la secrezione, nello spazio extracellulare, la procollagene peptidasi taglia i domini globulari: il tropocollagene diventa bastoncellare e può disporsi in fibrille.",
  src=BI)

q("u1129-028", C, "m", "41", "Che cosa tiene insieme le tre catene di procollagene quando iniziano ad associarsi?", [
  "Ponti disolfuro tra le loro estremità C-terminali",
  "Legami crociati di allisina tra le estremità N-terminali",
  "Legami a idrogeno tra le idrossilisine glicosilate",
  "Ponti salini tra le glicine del tratto centrale",
  "Legami covalenti formati dalla procollagene peptidasi",
  ], 0,
  "Le tre catene di α-procollagene si associano dopo aver formato ponti disolfuro tra i domini C-terminali; poi si avvolgono a tripla elica e vengono secrete. I legami crociati di allisina si formano solo fuori dalla cellula, nelle fibrille.",
  note="Sbobina di Biochimica I, p. 41: scrive che la glicosilazione avviene su «Pro o OH-Pro» e che il procollagene viene secreto «nello spazio extracellulare (citosol)»; la glicosilazione è sull'idrossilisina e lo spazio extracellulare non è il citosol.",
  src=BI)

q("u1129-029", C, "f", "41–42", "Quale minerale si deposita sul collagene nell'osso?", [
  "L'idrossiapatite, un fosfato di calcio",
  "La fluoroapatite, un fluoruro di sodio",
  "Il carbonato di calcio, come nelle conchiglie",
  "L'ossalato di calcio, come nei calcoli renali",
  "Il solfato di calcio, come nel gesso",
  ], 0,
  "Nell'osso la fase minerale è l'idrossiapatite, 3Ca₃(PO₄)₂·Ca(OH)₂. Nello smalto il fluoro può sostituire l'OH formando fluoroapatite, 3Ca₃(PO₄)₂·CaF₂, che non è un fluoruro di sodio.",
  note="Sbobina di Biochimica I, p. 41–42: indica la fluoroapatite come minerale dello smalto; lo smalto è fatto soprattutto di idrossiapatite, in cui il fluoro sostituisce in parte l'OH formando fluoroapatite (più resistente agli acidi).",
  src=BI)

q("u1129-030", C, "m", "42", "Nell'osso, a che cosa servono gli spazi tra una molecola di tropocollagene e la successiva?", [
  "Sono i punti dove si depositano i cristalli di idrossiapatite",
  "Lasciano passare l'acqua che idrata le catene glicosilate",
  "Ospitano le lisil ossidasi che formano i legami crociati covalenti",
  "Permettono agli osteoclasti di agganciarsi alle fibre",
  "Contengono i domini globulari non ancora rimossi",
  ], 0,
  "Nella disposizione sfalsata testa-coda tra una molecola (circa 3000 Å) e la successiva restano vuoti di circa 400 Å, dove si depositano i cristalli di idrossiapatite (fase minerale) che danno rigidità alla fase organica.",
  src=BI)

q("u1129-031", C, "m", "42", "Quali enzimi degradano il collagene fuori dalla cellula?", [
  "Metalloproteasi della matrice: la collagenasi per il collagene fibrillare, la gelatinasi per quello non fibrillare",
  "Catepsine dei lisosomi: la catepsina B per il collagene fibrillare, la D per quello non fibrillare",
  "Serina proteasi: la tripsina per il collagene fibrillare, l'elastasi per quello non fibrillare",
  "Metalloproteasi della matrice: la gelatinasi per il collagene fibrillare, la collagenasi per quello non fibrillare",
  "Il proteasoma extracellulare, dopo che il collagene vecchio è stato marcato con ubiquitina",
  ], 0,
  "La degradazione extracellulare è opera delle metalloproteasi della matrice (MMP): collagenasi per il fibrillare, gelatinasi per il non fibrillare (FACIT). Quella intracellulare del collagene anomalo avviene nei lisosomi.",
  src=BI)

q("u1129-032", C, "l", "43", "Quale legame crociato del collagene si forma da un residuo di lisina e due di idrossilisina?", [
  "Idrossipiridinio",
  "Lisinonorleucina",
  "Desmosina",
  "Base di Schiff",
  "Aldolo dell'allisina",
  ], 0,
  "Tra due allisine si forma un aldolo; tra allisina e lisina una base di Schiff, che ridotta dà lisinonorleucina; da una lisina e due idrossilisine si forma l'idrossipiridinio. La desmosina, da quattro lisine, è il legame crociato dell'elastina (non è nelle sbobine, Lehninger).",
  src=BI)

q("u1129-033", C, "h", "43", "Nella formazione dei legami crociati del collagene, da quali gruppi si forma la base di Schiff?", [
  "Dall'aldeide di un'allisina e dal gruppo ε-amminico di una lisina, con perdita di acqua",
  "Dal carbossile di un'allisina e dal gruppo ε-amminico di una lisina, con perdita di acqua",
  "Da due aldeidi di allisina affiancate, per condensazione aldolica con perdita di acqua",
  "Dall'ossidrile di un'idrossilisina e dall'aldeide di un'allisina, con perdita di acqua",
  "Da due gruppi ε-amminici di lisina, ossidati insieme dalla lisil ossidasi con perdita di acqua",
  ], 0,
  "La lisil ossidasi trasforma l'ε-NH₂ di una lisina in aldeide (allisina). L'aldeide reagisce con l'ε-NH₂ di una lisina vicina formando un doppio legame C=N (base di Schiff); due allisine danno invece una condensazione aldolica.",
  note="Sbobina di Biochimica I, p. 43: scrive che nella base di Schiff «reagiscono il gruppo amminico e il gruppo carbossilico»; reagiscono il gruppo amminico della lisina e il gruppo aldeidico dell'allisina.",
  src=BI)

q("u1129-034", C, "a", "44", "Perché nell'embrione e nella pelle del feto prevalgono collageni di tipo FACIT?", [
  "Hanno triple eliche interrotte da tratti globulari, quindi fibre meno rigide e più facili da rimodellare",
  "Hanno molti più legami crociati covalenti, quindi resistono meglio alle forti trazioni della crescita rapida",
  "Non sono glicosilati, quindi legano meno acqua e formano fibre più compatte e sottili",
  "Non richiedono la vitamina C per maturare, che nel feto è carente fino alla nascita",
  "Sono resistenti a collagenasi e gelatinasi, quindi restano stabili e intatti per tutto lo sviluppo fetale",
  ], 0,
  "I FACIT (Fibril Associated Collagens with Interrupted Triple helices, tipi 9, 12, 14) hanno tratti globulari che disturbano l'ordine testa-coda: le fibre sono più elastiche e vengono rimodellate facilmente; sono degradati dalla gelatinasi.",
  src=BI)

# ── Biochimica I: struttura terziaria e folding (p. 46–60) ─────────────────
q("u1129-035", "d3-terziaria", "m", "46–47", "Nella gliceraldeide 3-fosfato deidrogenasi, a che cosa serve il dominio piatto fatto quasi solo di foglietti β?", [
  "A formare il contatto con un'altra catena polipeptidica",
  "A legare il NAD⁺ nella tasca idrofobica centrale dell'enzima",
  "A ancorare l'enzima alla membrana plasmatica",
  "A legare il substrato fosforilato con le sue lisine basiche",
  "A cambiare conformazione quando si lega l'ATP",
  ], 0,
  "Le superfici piatte di foglietti β sono tipiche delle regioni con cui una catena si associa a un'altra: le facce piatte di due subunità si affiancano e formano il contatto intermolecolare.",
  src=BI)

C = "d3-folding"

q("u1129-036", C, "f", "55", "Che tipo di agenti sono l'urea e la guanidina?", [
  "Agenti caotropici che denaturano le proteine",
  "Agenti riducenti che rompono i ponti disolfuro",
  "Agenti ossidanti che formano i ponti disolfuro",
  "Chaperoni chimici che stabilizzano il folding",
  "Agenti alchilanti che bloccano le cisteine",
  ], 0,
  "Urea e guanidina sono agenti caotropici: competono con le interazioni idrofobiche tra i residui apolari e denaturano la proteina. Per rompere i ponti disolfuro serve in più un riducente come il β-mercaptoetanolo.",
  src=BI)

q("u1129-037", C, "l", "57", "Quale reagente con due gruppi -SH si usa, in alternativa al β-mercaptoetanolo, per ridurre i ponti disolfuro?", [
  "Il ditiotreitolo (DTT)",
  "Lo iodoacetato",
  "Il glutatione ossidato",
  "L'urea",
  "La guanidina",
  ], 0,
  "Il ditiotreitolo, con due gruppi tiolici, è un riducente molto forte. Lo iodoacetato carbossimetila le cisteine e l'acido performico le ossida ad acido cisteico; urea e guanidina sono caotropici.",
  src=BI)

q("u1129-038", C, "h", "58", "Nell'esperimento di Anfinsen, perché i ponti disolfuro corretti si riformano spontaneamente?", [
  "Il ripiegamento corretto porta le cisteine giuste una di fronte all'altra prima dell'ossidazione",
  "L'ossigeno riconosce le coppie di cisteine corrette e ossida solo quelle tra loro più vicine",
  "Il β-mercaptoetanolo rimasto in soluzione forma lui stesso i ponti corretti al posto della proteina",
  "L'urea rimasta lega le cisteine sbagliate e impedisce che formino ponti disolfuro",
  "Le cisteine si legano in ordine di sequenza, la prima con la seconda e così via",
  ], 0,
  "Con 8 cisteine le combinazioni possibili sono 105, ma ritorna sempre l'unica corretta: i gruppi SH giusti si trovano affacciati perché la catena si ripiega prima nella conformazione nativa, determinata dalla sequenza.",
  src=BI)

q("u1129-039", C, "l", "59", "Quale famiglia di chaperoni eucariotici facilita soprattutto le fasi tardive del ripiegamento di proteine della trasduzione del segnale?", [
  "Hsp90",
  "Hsp70",
  "Hsp60",
  "Hsp10",
  "Proteina disolfuro isomerasi",
  ], 0,
  "Hsp70 (DnaK) lega le catene nascenti sul ribosoma; Hsp60 e Hsp10 (GroEL e GroES) formano la camera delle chaperonine; Hsp90 aiuta le fasi tardive del ripiegamento, per esempio di proteine della trasduzione del segnale.",
  src=BI)

q("u1129-040", C, "m", "59–60", "Che cosa distingue l'intervento di Hsp70 da quello delle chaperonine GroEL/GroES?", [
  "Hsp70 lega le catene già sul ribosoma; le chaperonine ripiegano quelle rimaste malripiegate",
  "Hsp70 forma una camera chiusa con 14 subunità; le chaperonine legano le catene sul ribosoma",
  "Hsp70 degrada le catene malripiegate; le chaperonine le marcano con l'ubiquitina",
  "Hsp70 lavora solo nel reticolo; le chaperonine solo nei mitocondri e nei lisosomi",
  "Hsp70 non consuma ATP; le chaperonine consumano 14 ATP per ogni ciclo completo",
  ], 0,
  "Circa l'85% delle catene si ripiega da solo o con Hsp70 (con DnaJ e GrpE), che le lega già durante la sintesi; il restante 15% richiede anche GroEL/GroES, che non legano le proteine native ma solo quelle malripiegate. Anche Hsp70 idrolizza ATP.",
  src=BI)


# ── Domande ragionate (h) ──────────────────────────────────────────────────
q("u1129-041", "d3-terziaria", "h", "33–34", "Un peptide con un solo triptofano (ε₂₈₀ ≈ 5500 M⁻¹ cm⁻¹, gli altri residui non assorbono) dà A₂₈₀ = 0,55 in una cuvetta da 1 cm. Qual è la sua concentrazione?", [
  "0,1 mM",
  "1 mM",
  "0,01 mM",
  "0,55 mM",
  "10 mM",
  ], 0,
  "Legge di Lambert-Beer: A = ε · c · l, quindi c = 0,55 / (5500 × 1) = 1 × 10⁻⁴ M = 0,1 mM. La sbobina dà per il triptofano un ε «di quasi 5 mila»; il valore usato qui (circa 5500) è quello del Lehninger.",
  src=BI)

q("u1129-042", "m3-atpsintasi", "h", "103–105", "In mitocondri che respirano si blocca l'ATP/ADP traslocasi. Che cosa succede al consumo di O₂?", [
  "Cala: senza ADP nella matrice l'ATP sintasi si ferma, il gradiente resta alto e frena la catena",
  "Aumenta: l'ATP non esce, si accumula nella matrice e attiva allostericamente la catena",
  "Non cambia: la traslocasi serve solo a esportare ATP e non tocca il trasporto di elettroni",
  "Aumenta: i protoni rientrano attraverso la traslocasi ferma, come con un disaccoppiante",
  "Cala solo se manca anche il fosfato: l'ADP entra comunque per diffusione dalla membrana esterna",
  ], 0,
  "Senza traslocasi l'ADP citosolico non entra: l'ATP sintasi resta senza substrato, i protoni non rientrano, il gradiente rimane alto e il trasporto di elettroni rallenta, come con l'oligomicina. La membrana interna è impermeabile all'ADP. Ragionamento non esplicito nelle sbobine, basato su p. 103–105.",
  src=BII)

q("u1129-043", "d3-folding", "h", "56–57", "Per determinare la sequenza di una proteina si riducono i ponti disolfuro con β-mercaptoetanolo e poi si aggiunge iodoacetato. Perché?", [
  "Per carbossimetilare le cisteine ridotte e impedire che i ponti disolfuro si riformino",
  "Per ossidare le cisteine ad acido cisteico e rendere la proteina più solubile in acqua",
  "Per eliminare il β-mercaptoetanolo in eccesso, che altrimenti taglierebbe la catena",
  "Per denaturare la proteina, perché il β-mercaptoetanolo da solo non rompe i legami deboli",
  "Per tagliare la catena dopo ogni cisteina e ottenere frammenti di lunghezza nota",
  ], 0,
  "Dopo la riduzione le cisteine -SH possono riossidarsi formando ponti a caso. Lo iodoacetato si lega covalentemente al tiolo (cisteina carbossimetilata) e lo blocca. In alternativa l'acido performico ossida le cisteine ad acido cisteico (-SO₃⁻), con lo stesso scopo.",
  src=BI)

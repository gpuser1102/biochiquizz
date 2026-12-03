"""Giro 2026-12-03, blocco 3 – argomenti meno coperti: Biochimica I (struttura primaria e
terziaria, eme e mioglobina, legame dell'O₂, modulatori allosterici, HbF e geni delle globine,
studio del DNA) e Biochimica II (adipochine, trigliceridi e gliceroneogenesi, fosfolipidi,
corpi chetonici, digestione delle proteine)."""
from bank_common import q

BI, BII = "Biochimica I", "Biochimica II"

# ── Biochimica I: struttura primaria (pp. 25–27) ───────────────────────────
C = "d3-primaria"

q("u1203-201", C, "f", "26", "Secondo la sbobina, dove passa il confine convenzionale tra peptide e polipeptide?", [
  "Peptide sotto i 20 residui, polipeptide sopra i 20",
  "Peptide sotto i 100 residui, polipeptide sopra i 100",
  "Peptide sotto i 50 residui, polipeptide sopra i 50",
  "Peptide sotto i 10 residui, polipeptide sopra i 10",
  "Peptide sotto i 500 residui, polipeptide sopra i 500",
  ], 2,
  "La sbobina fissa il limite a 50 amminoacidi: sotto è un peptide, sopra un polipeptide. È una convenzione: la lunghezza dipende dal messaggio dell'mRNA (codone di stop).",
  src=BI)

q("u1203-204", C, "h", "25", "Due proteine umane di 300 residui hanno il 90% di residui identici nelle stesse posizioni. Che cosa è più ragionevole aspettarsi?", [
  "Hanno funzioni diverse, perché basta un residuo a cambiare tutto",
  "Hanno la stessa sequenza di DNA, perché il codice non è degenerato",
  "Si ripiegano in modo diverso, perché il 10% basta a cambiare il fold",
  "Sono la stessa proteina, diversa solo per modifiche post-traduzionali",
  "Sono della stessa famiglia, con struttura e funzione simili tra loro",
  ], 4,
  "Dalla somiglianza di sequenza si identificano famiglie di proteine con caratteristiche strutturali e funzionali comuni, perché la sequenza determina il ripiegamento. Una singola sostituzione può essere grave, ma non è l'aspettativa generale; il codice genetico è degenerato.",
  src=BI)

# ── Biochimica I: struttura terziaria (pp. 32–35, 46–48) ───────────────────
C = "d3-terziaria"

q("u1203-205", C, "m", "32", "Tra le forze che stabilizzano la struttura terziaria, quale è un legame covalente?", [
  "Il ponte disolfuro tra due cisteine affacciate",
  "Il ponte salino tra una lisina e un glutammato",
  "Il legame a idrogeno tra due serine vicine",
  "L'interazione idrofobica tra leucina e valina",
  "L'interazione di van der Waals tra due fenilalanine",
  ], 0,
  "Il ponte disolfuro è un legame covalente S–S che si forma per ossidazione di due cisteine vicine nello spazio, in ambiente ossidante. Ponti salini, legami a idrogeno e interazioni idrofobiche sono interazioni deboli.",
  note="Sbobina di Biochimica I, p. 32: elenca i ponti disolfuro tra le «interazioni non covalenti» che stabilizzano la struttura tridimensionale. Il ponte disolfuro è un legame covalente, come dice la stessa sbobina a p. 24 (Lehninger).",
  src=BI)

q("u1203-206", C, "f", "46", "Quale di queste proteine NON è una proteina globulare?", [
  "Mioglobina",
  "Immunoglobulina G",
  "Lisozima",
  "Ribonucleasi A",
  "α-Cheratina",
  ], 4,
  "L'α-cheratina è una proteina fibrosa (un solo tipo di struttura secondaria, funzione strutturale). Enzimi, proteine di trasporto, proteine regolatrici e immunoglobuline sono globulari.",
  src=BI)

q("u1203-208", C, "a", "33–35", "Una proteina è insolubile in acqua, ha quasi solo un tipo di struttura secondaria ripetuto e una struttura terziaria semplice e allungata. Quale funzione è più probabile?", [
  "Catalitica, come enzima di una via metabolica del citosol",
  "Strutturale, per dare resistenza o elasticità a un tessuto",
  "Di trasporto dell'O₂, grazie a un gruppo prostetico legato",
  "Regolatrice, con cambi conformazionali legati a un ligando",
  "Di difesa, come un anticorpo che lega antigeni molto diversi",
  ], 1,
  "Sono i caratteri delle proteine fibrose (cheratine, collagene, fibroina): rigide, insolubili, con un elemento di struttura secondaria ripetuto, adatte a resistenza e protezione. Catalisi, trasporto e regolazione richiedono la forma globulare e cambi conformazionali.",
  src=BI)

q("u1203-209", C, "l", "47", "Con quale altro nome la sbobina chiama i motivi, cioè le combinazioni di pochi elementi di struttura secondaria consecutivi?", [
  "Domini globulari",
  "Strutture quaternarie",
  "Ripiegamenti random coil",
  "Strutture supersecondarie",
  "Unità protomeriche",
  ], 3,
  "I motivi (strutture supersecondarie) sono due o più elementi di struttura secondaria uniti da connessioni, come il cappio β-α-β; più motivi formano un dominio.",
  src=BI)

# ── Biochimica I: eme e mioglobina (pp. 69–72) ─────────────────────────────
C = "d4-eme"

q("u1203-210", C, "f", "69", "Tra quali eliche della mioglobina (e di ciascuna catena dell'emoglobina) è compreso l'eme?", [
  "E ed F", "C e D", "A e B", "G e H", "B ed E"], 0,
  "La tasca idrofobica a V che ospita l'eme è delimitata dalle eliche E ed F: sull'elica F c'è l'istidina prossimale F8, sulla E l'istidina distale E7.",
  src=BI)

q("u1203-211", C, "l", "70", "Quali sostituenti porta la protoporfirina IX sui quattro anelli pirrolici?", [
  "4 vinili, 2 metili e 2 propionati",
  "4 propionati, 2 metili e 2 vinili",
  "4 metili, 2 vinili e 2 acetati",
  "4 etili, 2 vinili e 2 propionati",
  "4 metili, 2 vinili e 2 propionati",
  ], 4,
  "Otto sostituenti: 4 metili, 2 vinili e 2 gruppi propionato (la sbobina li chiama «propionilici»). Possono disporsi in 15 combinazioni; quella dell'eme è la protoporfirina IX.",
  src=BI)

q("u1203-213", C, "m", "71", "Che cosa distingue l'eme a dall'eme b di emoglobina e mioglobina?", [
  "Due legami tioetere con cisteine della proteina",
  "Il ferro stabilmente bloccato nello stato ferrico",
  "L'assenza dei due gruppi propionato sugli anelli",
  "Un atomo di rame al posto del ferro al centro",
  "Una lunga catena isoprenica legata all'anello",
  ], 4,
  "Nell'eme a un sostituente è sostituito da una catena isoprenica (come nel citocromo a); i legami tioetere con due cisteine sono tipici dell'eme c. Non è nelle sbobine che l'eme a ha anche un gruppo formile al posto di un metile (Lehninger).",
  src=BI)

q("u1203-214", C, "h", "72", "In una mioglobina mutante l'istidina distale E7 è sostituita da glicina. Che cosa ci si aspetta?", [
  "Il CO non si lega più e l'O₂ si lega con affinità molto maggiore",
  "Il ferro si stacca dall'eme, perché manca il quinto ligando proteico",
  "Il CO si lega più facilmente e l'O₂ perde il legame a H che lo stabilizza",
  "La proteina diventa cooperativa e la curva di saturazione è sigmoide",
  "L'eme si ossida subito, perché la glicina coordina il ferro al posto dell'O₂",
  ], 2,
  "L'His E7 fa un legame a idrogeno con l'O₂ legato e con il suo ingombro sfavorisce il CO, che si legherebbe perpendicolare all'eme. Senza di essa il CO è meno ostacolato e l'O₂ è meno stabilizzato. Il quinto ligando è l'His F8, che resta; un monomero non diventa cooperativo.",
  src=BI)

# ── Biochimica I: legame dell'O₂ all'emoglobina (pp. 75–78) ───────────────
C = "d4-legame"

q("u1203-215", C, "f", "76", "Come si chiama la conformazione della deossiemoglobina, a bassa affinità per l'O₂?", [
  "R (rilassata)", "M (meta)", "F (fetale)", "T (tesa)", "C (carbammino)"], 3,
  "La deossiemoglobina è un tetramero rigido, la forma T, tenuto insieme da ponti salini; la rotazione di circa 15° di α1β1 rispetto ad α2β2 porta alla forma R, ad alta affinità.",
  src=BI)

q("u1203-217", C, "m", "75", "Perché il primo O₂ si lega all'emoglobina con difficoltà?", [
  "Deve spostare il 2,3-BPG, che occupa i siti di legame dell'eme",
  "Deve rompere i ponti salini che tengono rigida la forma T",
  "Deve ridurre il ferro, che nella forma T è allo stato ferrico",
  "Deve competere con il CO, sempre legato alla prima subunità",
  "Deve aspettare che la CO₂ si stacchi dal ferro di quell'eme",
  ], 1,
  "Il legame del primo O₂ deve indurre un cambio conformazionale nella sua subunità e nei contatti con le altre, rompendo la rete di ponti salini della forma T; le subunità successive legano con affinità maggiore. Il 2,3-BPG sta nella cavità centrale, non sull'eme.",
  src=BI)

q("u1203-218", C, "l", "77", "Nella forma T, con quali residui della catena α2 forma ponti salini l'Arg141 C-terminale della catena α1?", [
  "Asp126 e Lys127",
  "Asp94 e Lys40",
  "Lys82 e His143",
  "Val1 e His2",
  "Tyr140 e Val93",
  ], 0,
  "La catena laterale dell'Arg141 fa un ponte salino con l'Asp126 e il suo carbossile terminale con la Lys127 di α2; con l'N-terminale di α2 interagisce tramite uno ione cloruro. Asp94 e Lys40 sono i partner dell'His146 delle catene β.",
  src=BI)

q("u1203-219", C, "h", "78", "Immagina un'emoglobina che non riesce mai a lasciare la forma T. Che cosa succederebbe?", [
  "Si saturerebbe nei polmoni ma non cederebbe O₂ ai tessuti periferici",
  "Avrebbe una curva iperbolica identica a quella della mioglobina",
  "Sarebbe più cooperativa, perché tutti i ponti salini resterebbero",
  "Cederebbe tutto l'O₂ già nei polmoni, prima di arrivare ai tessuti",
  "Nei polmoni si caricherebbe solo in parte e porterebbe poco O₂",
  ], 4,
  "Con tutti i siti a bassa affinità, anche alla pO₂ alveolare la saturazione resterebbe parziale e la quantità di O₂ trasportata sarebbe bassa. Il problema opposto (si carica ma non cede) è quello di un'emoglobina bloccata in R. La cooperatività nasce proprio dalla transizione T → R.",
  src=BI)

# ── Biochimica I: modulatori allosterici (pp. 79–83) ───────────────────────
C = "d4-modulatori"

q("u1203-220", C, "f", "82", "Da quale intermedio della glicolisi si forma il 2,3-BPG negli eritrociti?", [
  "3-Fosfoglicerato",
  "Fosfoenolpiruvato",
  "Fruttosio 1,6-bisfosfato",
  "1,3-Bisfosfoglicerato",
  "Diidrossiacetone fosfato",
  ], 3,
  "Una mutasi sposta il fosfato dalla posizione 1 alla 2 dell'1,3-bisfosfoglicerato; il 2,3-BPG rientra nella glicolisi solo quando una fosfatasi toglie il fosfato in 2, dando 3-fosfoglicerato.",
  src=BI)

q("u1203-221", C, "m", "83", "Perché il 2,3-BPG si stacca quando l'emoglobina passa alla forma R?", [
  "Il ferro dell'eme lo ossida e ne libera i due gruppi fosfato",
  "Le istidine del sito si deprotonano tutte a pH alcalino",
  "L'O₂ lo sposta occupando lo stesso sito di legame",
  "La cavità centrale tra le subunità si restringe e lo espelle",
  "La CO₂ lo sostituisce legandosi agli stessi residui",
  ], 3,
  "Il 2,3-BPG si lega nel canale centrale della deossiemoglobina; nella transizione T → R il canale si restringe e il 2,3-BPG esce. Per questo il suo legame stabilizza la forma T e abbassa l'affinità per l'O₂.",
  src=BI)

q("u1203-222", C, "m", "83", "Dopo l'aumento del 2,3-BPG, quale adattamento a lungo termine all'alta quota descrive la sbobina?", [
  "Più eritropoietina dai reni e più globuli rossi",
  "Più HbF negli eritrociti e meno HbA",
  "Più anidrasi carbonica e più bicarbonato nel sangue",
  "Più metaemoglobina reduttasi e più NADH",
  "Più HbA2 nel sangue al posto dell'HbA",
  ], 0,
  "Nelle prime ore raddoppia il 2,3-BPG, che sposta la curva a destra; poi il rene produce più eritropoietina, che aumenta la produzione di globuli rossi.",
  src=BI)

q("u1203-224", C, "h", "83", "In una variante dell'emoglobina le Lys82 delle catene β sono sostituite da un residuo neutro. Che cosa ci si aspetta?", [
  "Lega più 2,3-BPG: curva a destra e più O₂ ceduto ai tessuti",
  "Perde l'effetto Bohr, perché la Lys82 è il principale sensore di pH",
  "Lega meno 2,3-BPG: curva a sinistra e meno O₂ ceduto ai tessuti",
  "Perde la cooperatività, perché la Lys82 fa i contatti di impaccamento",
  "Non cambia nulla, perché il 2,3-BPG lega le catene α e non le β",
  ], 2,
  "La Lys82 è una delle cariche positive delle catene β che trattengono il 2,3-BPG: togliendola il legame si indebolisce, la forma T è meno stabilizzata e l'affinità per l'O₂ sale, come nell'HbF. Il sensore di pH principale è l'His146.",
  note="Sbobina di Biochimica I, p. 83: c'è scritto che nel sito del 2,3-BPG sporgono «le estremità amminiche delle catene α con l'istidina in posizione 2». Sono gli N-terminali (Val1) e le His2 delle catene β, insieme a Lys82 e His143 β (Lehninger).",
  src=BI)

# ── Biochimica I: HbF, difese antiossidanti, geni delle globine (pp. 84–88) ─
C = "d4-hbf"

q("u1203-225", C, "f", "86", "Dove avviene l'eritropoiesi nell'embrione, prima di passare al fegato fetale?", [
  "Nel midollo osseo rosso",
  "Nella milza fetale",
  "Nel timo embrionale",
  "Nel sacco vitellino",
  "Nella placenta materna",
  ], 3,
  "Nell'embrione i globuli rossi si formano nel sacco vitellino, poi nel fegato del feto; il midollo osseo resta la sede dell'eritropoiesi per tutta la vita.",
  note="Sbobina di Biochimica I, p. 86: c'è scritto che il fegato fetale viene sostituito nel terzo trimestre dalla milza e poi dal midollo. In realtà la milza dà solo un contributo minore accanto al fegato, e nel terzo trimestre l'eritropoiesi passa al midollo osseo.",
  src=BI)

q("u1203-227", C, "l", "87", "Su quali cromosomi si trovano, nell'ordine, il gene della mioglobina e i geni delle catene α?", [
  "16 e 11", "11 e 22", "22 e 16", "22 e 11", "16 e 22"], 2,
  "La mioglobina è sul cromosoma 22; le catene α (e le ζ) sul 16, con 2 geni α per cromosoma (4 in tutto); la β e le simili (ε, γ, δ) sull'11.",
  src=BI)

q("u1203-228", C, "a", "85", "Perché un neonato con β-talassemia major in genere sta bene nei primi mesi di vita?", [
  "Ha ancora molta HbA2, α2δ2, che sostituisce del tutto l'HbA",
  "Ha ancora molta Gower-1, ζ2ε2, che resta fino al primo anno",
  "Le catene α in eccesso formano tetrameri α4 ben funzionanti",
  "Riceve la mioglobina materna attraverso la placenta",
  "Ha ancora molta HbF, α2γ2, che non richiede catene β",
  ], 4,
  "L'HbF (α2γ2) prevale fino ai primi mesi e diminuisce mentre sale la sintesi delle catene β: finché c'è HbF il difetto delle β non pesa. Il decorso clinico della talassemia non è nelle sbobine (Lehninger).",
  src=BI)

q("u1203-229", C, "h", "85", "Un eritrocita produce poco NADPH. Quale passaggio della difesa antiossidante si inceppa?", [
  "La superossido dismutasi non converte più il superossido in H₂O₂",
  "La metaemoglobina reduttasi resta senza NADPH e il Fe³⁺ si accumula",
  "La glutatione reduttasi non rigenera il GSH e l'H₂O₂ si accumula",
  "L'anidrasi carbonica si blocca e il bicarbonato si accumula",
  "La glutatione perossidasi usa NADPH al posto del GSH e si blocca",
  ], 2,
  "La glutatione reduttasi usa NADPH per riportare GSSG a GSH; senza GSH la glutatione perossidasi non elimina l'H₂O₂, con danno a lipidi di membrana e proteine. La metaemoglobina reduttasi usa NADH. Il deficit di G6PD come causa non è nelle sbobine (Lehninger).",
  src=BI)

q("u1203-230", C, "h", "88", "Si scopre una variante dell'emoglobina con un residuo di superficie sostituito, lontano dalla tasca dell'eme e dalle interfacce. Che cosa è più probabile?", [
  "Blocca la transizione T → R, come le mutazioni dell'interfaccia α1β2",
  "Fa perdere l'eme, perché la tasca idrofobica si riempie d'acqua",
  "Ossida il ferro e causa una metaemoglobinemia congenita con cianosi",
  "Abolisce l'effetto Bohr, come la sostituzione His146 → Asp delle β",
  "È silente: la funzione resta normale e la variante non dà malattia",
  ], 4,
  "Delle oltre 500 varianti note molte sono silenti: le sostituzioni senza effetto stanno verso l'esterno, fuori dalle zone di contatto. Quelle patologiche si concentrano nella tasca dell'eme e nelle interfacce, soprattutto α1β2.",
  src=BI)

# ── Biochimica I: studio del DNA (pp. 229–230) ─────────────────────────────
C = "d13-studio"

q("u1203-231", C, "f", "230", "Perché i coloranti intercalanti usati per vedere il DNA nei gel vanno maneggiati con cautela?", [
  "Sono potenziali cancerogeni, perché si inseriscono tra le basi impilate",
  "Sono forti ossidanti, perché rompono i legami a idrogeno tra le basi",
  "Sono corrosivi, perché idrolizzano i legami fosfodiestere del DNA",
  "Sono radioattivi, perché emettono fluorescenza sotto la luce UV",
  "Sono tossici per il fegato, perché vengono metabolizzati in fenoli",
  ], 0,
  "Sono molecole idrofobiche con anelli aromatici eterociclici che si inseriscono tra le basi impilate: alterano la struttura del DNA e sono potenzialmente cancerogeni. Diventano fluorescenti solo a contatto con il DNA.",
  src=BI)

q("u1203-232", C, "a", "230", "Che cosa serve, oltre al campione, per misurare la concentrazione di DNA con il fluorimetro?", [
  "Il coefficiente di estinzione del DNA a 260 nm e il cammino ottico",
  "Un bianco senza fluorescenza e standard noti per la retta di taratura",
  "Un campione di proteine pure, per sottrarre l'assorbanza a 280 nm",
  "Un gel di agarosio con un marcatore di lunghezza nota per il confronto",
  "Un'aliquota denaturata al calore, per misurare l'effetto ipercromico",
  ], 1,
  "La fluorimetria richiede un controllo negativo per lo zero e standard a concentrazione nota per costruire la retta di taratura; è circa 1000 volte più sensibile della spettrofotometria e le proteine non interferiscono.",
  note="Sbobina di Biochimica I, p. 230: per la retta di taratura del fluorimetro c'è scritto che «si registra l'assorbimento». Il fluorimetro eccita il campione e misura la fluorescenza emessa, non l'assorbanza (lo dice la stessa sbobina poco dopo).",
  src=BI)

q("u1203-233", C, "l", "230", "Quale rapporto A260/A280 indica un RNA puro, secondo la sbobina?", [
  "Circa 1,6–1,8", "Circa 1,0–1,3", "Circa 2,0–2,3", "Circa 0,5–0,6", "Circa 3,0–3,5"], 2,
  "Per l'RNA il rapporto deve essere almeno 2,0–2,3; per il DNA almeno 1,6 (fino a circa 2). Valori più bassi indicano in genere proteine contaminanti, che assorbono a 280 nm.",
  src=BI)

q("u1203-234", C, "a", "229", "Perché il DNA a doppia elica assorbe a 260 nm meno di quello denaturato?", [
  "I legami a idrogeno tra le basi assorbono la luce al posto loro",
  "Lo scheletro zucchero-fosfato scherma le basi dalla luce UV",
  "Nella doppia elica metà delle basi è nascosta nel solco minore",
  "L'impilamento delle basi nella doppia elica ne riduce l'assorbimento",
  "Il DNA nativo è superavvolto e quindi espone meno basi alla luce",
  ], 3,
  "Le basi impilate interagiscono tra loro e assorbono meno (ipocromismo); quando la doppia elica si separa l'impilamento si perde e l'assorbanza sale (effetto ipercromico).",
  note="Sbobina di Biochimica I, p. 229: c'è scritto che «nella doppia elica sono le basi azotate impilate ad assorbire la luce UV», come se l'impilamento causasse l'assorbimento. In realtà l'impilamento lo riduce, e con la denaturazione le basi separate assorbono di più (Lehninger).",
  src=BI)

# ── Biochimica II: adipochine (pp. 286–287) ────────────────────────────────
C = "m9-adipochine"

q("u1203-235", C, "m", "286", "Che effetto ha sull'appetito l'α-MSH, derivato dalla POMC dei neuroni del nucleo arcuato?", [
  "Lo aumenta, stimolando la produzione di neuropeptide Y",
  "Lo riduce, perché è un segnale anoressigeno di sazietà",
  "Lo riduce, bloccando la secrezione pancreatica di insulina",
  "Lo aumenta, bloccando la secrezione adiposa di leptina",
  "Nessuno, perché agisce solo sui melanociti della pelle",
  ], 1,
  "Leptina e insulina stimolano i neuroni del nucleo arcuato a produrre POMC; l'α-MSH che ne deriva è un segnale anoressigeno e riduce la fame, mentre il neuropeptide Y la stimola. Il bersaglio dell'α-MSH (recettore MC4R) non è nelle sbobine (Lehninger).",
  note="Sbobina di Biochimica II, p. 286: c'è scritto che «quando stiamo al sole abbiamo anche fame perché l'α-MSH... è un inibitore dell'appetito» (frase contraddittoria) e che i neuroni del nucleo arcuato producono la POMC «nell'ipofisi». L'α-MSH riduce l'appetito, e la POMC che regola la fame è prodotta dai neuroni del nucleo arcuato dell'ipotalamo (Lehninger).",
  src=BII)

q("u1203-237", C, "a", "287", "Quale sequenza descrive la trasduzione del segnale della leptina nell'ipotalamo?", [
  "Leptina → recettore 7TM → proteina Gs → AMPc → PKA → CREB nel nucleo",
  "Leptina → recettore nucleare nel citosol → complesso che lega il DNA",
  "Leptina → recettore che si autofosforila su Tyr → Ras → MAP chinasi",
  "Leptina → recettore → Gq → fosfolipasi C → IP₃ → Ca²⁺ → calmodulina",
  "Leptina → recettore dimero → JAK fosforila Tyr → dimeri di STAT nel nucleo",
  ], 4,
  "Il legame induce la dimerizzazione del recettore; JAK fosforila residui di Tyr del recettore, le STAT legate vengono fosforilate, dimerizzano ed entrano nel nucleo, dove regolano geni come quello della POMC. Il recettore non ha attività chinasica propria.",
  src=BII)

q("u1203-238", C, "h", "286", "Un topo ha il gene della leptina (OB) normale ma il recettore della leptina non funzionante. Che cosa ti aspetti?", [
  "Obesità, con leptina nel sangue quasi assente",
  "Magrezza, con leptina nel sangue molto alta",
  "Peso normale, perché basta l'insulina sull'arcuato",
  "Obesità, con leptina nel sangue molto alta",
  "Magrezza, con neuropeptide Y quasi assente",
  ], 3,
  "Il tessuto adiposo in eccesso produce molta leptina, ma il segnale non viene ricevuto: manca la sazietà, il neuropeptide Y non viene frenato e la termogenesi non si accende, come nel topo ob. Il topo con il recettore mutato (db) non è nelle sbobine (Lehninger).",
  src=BII)

# ── Biochimica II: trigliceridi e gliceroneogenesi (pp. 205–206) ───────────
C = "m7-tg"

q("u1203-240", C, "m", "206", "Come si è arrivati a scoprire la gliceroneogenesi?", [
  "Misurando il glicerolo nelle urine dopo una dieta priva di carboidrati",
  "Cercando la glicerolo chinasi nel tessuto adiposo e non trovandola",
  "Osservando che il fegato non esportava VLDL in assenza di glicerolo",
  "Studiando pazienti diabetici trattati con dosi alte di cortisolo",
  "Notando che gli adipociti senza insulina non riesterificavano mai",
  ], 1,
  "Non trovando la glicerolo chinasi nel tessuto adiposo, si è capito che l'adipocita forma il glicerolo 3-fosfato con una via diversa da quella epatica: piruvato → ossalacetato → PEP (PEPCK) → DHAP → glicerolo 3-fosfato.",
  src=BII)

q("u1203-241", C, "h", "206", "Un paziente assume da mesi alte dosi di cortisolo. Che effetto ti aspetti nel tessuto adiposo, secondo la sbobina?", [
  "Più gliceroneogenesi, meno acidi grassi liberi e meno insulino-resistenza",
  "Meno gluconeogenesi epatica, meno glicemia e meno insulino-resistenza",
  "Più glicerolo chinasi, più trigliceridi e meno acidi grassi nel sangue",
  "Meno gliceroneogenesi, più acidi grassi liberi e più insulino-resistenza",
  "Nessun effetto, perché la PEPCK adiposa non risponde al cortisolo",
  ], 3,
  "Nell'adipocita il cortisolo inibisce la PEPCK (nel fegato la induce): si forma meno glicerolo 3-fosfato, si riesterificano meno acidi grassi e quelli liberi nel sangue aumentano, con più insulino-resistenza.",
  src=BII)

# ── Biochimica II: biosintesi dei fosfolipidi (pp. 207–208) ────────────────
C = "m7-fosfolipidi"

q("u1203-242", C, "f", "207", "Quando l'inositolo si lega al CDP-diacilglicerolo per formare il fosfatidilinositolo, quale nucleotide si libera?", [
  "CDP", "CTP", "CMP", "AMP", "UMP"], 2,
  "Il fosfatidato reagisce con il CTP formando CDP-diacilglicerolo; l'inositolo attacca il fosfato legato al diacilglicerolo ed esce il CMP. Lo stesso CMP esce nella sintesi della cardiolipina.",
  src=BII)

q("u1203-243", C, "m", "208", "Secondo la sbobina, quale amminoacido è il precursore delle teste etanolammina e colina dei fosfolipidi?", [
  "Serina", "Glicina", "Metionina", "Treonina", "Cisteina"], 0,
  "La serina, simile all'etanolammina ma con un carbossile in più, è il precursore di queste teste. Non è nelle sbobine che la fosfatidilserina si decarbossila a fosfatidiletanolammina e questa si metila a fosfatidilcolina, con i metili dalla S-adenosilmetionina (Lehninger).",
  src=BII)

q("u1203-244", C, "h", "207–208", "Un inibitore blocca la fosfatidato fosfatasi. Quali sintesi ne risentono, secondo lo schema della sbobina?", [
  "Calano fosfatidilinositolo e cardiolipina; trigliceridi e fosfatidilcolina no",
  "Calano solo i trigliceridi; i fosfolipidi di membrana restano invariati",
  "Calano tutti i glicerolipidi, perché il fosfatidato non si forma più",
  "Calano trigliceridi e fosfatidilcolina; fosfatidilinositolo e cardiolipina no",
  "Non cala nulla, perché il DAG si forma anche dal CDP-diacilglicerolo",
  ], 3,
  "Il fosfatidato è il bivio: attivato a CDP-diacilglicerolo dà fosfatidilinositolo e cardiolipina; defosforilato a diacilglicerolo dà trigliceridi, fosfatidilcolina, fosfatidiletanolammina e fosfatidilserina. Bloccando la fosfatasi si perde il ramo del DAG, il fosfatidato si forma ancora.",
  src=BII)

# ── Biochimica II: corpi chetonici (pp. 189–192) ───────────────────────────
C = "m7-chetoni"

q("u1203-245", C, "f", "190", "Quale prodotto della chetogenesi non serve come fonte di energia e viene eliminato con il respiro?", [
  "Acetoacetato", "Acetato", "Butirrato", "Acetone", "Malonato"], 3,
  "L'acetone si forma dall'acetoacetato per decarbossilazione (spontanea o dell'acetoacetato decarbossilasi) quando l'acetoacetato è abbondante; è volatile e si espira. Acetoacetato e D-β-idrossibutirrato sono i corpi chetonici usati per energia.",
  src=BII)

q("u1203-246", C, "m", "191", "Arrivato al neurone, che cosa succede per prima cosa al β-idrossibutirrato?", [
  "Viene riossidato ad acetoacetato, con formazione di NADH",
  "Viene attivato dal succinil-CoA a β-idrossibutirril-CoA",
  "Viene decarbossilato ad acetone, che entra nel ciclo di Krebs",
  "Viene scisso dalla tiolasi in due molecole di acetil-CoA",
  "Viene fosforilato dall'ATP e poi avviato verso la glicolisi",
  ], 0,
  "Il β-idrossibutirrato va prima riossidato ad acetoacetato; poi la β-chetoacil-CoA transferasi trasferisce il CoA dal succinil-CoA all'acetoacetato e la tiolasi scinde l'acetoacetil-CoA in due acetil-CoA.",
  src=BII)

q("u1203-247", C, "a", "190", "Quante molecole di acetil-CoA servono, al netto, per formare una molecola di acetoacetato nel fegato?", [
  "3, perché tutte e tre restano nello scheletro dell'acetoacetato",
  "1, perché l'acetoacetato nasce dalla carbossilazione di un acetil-CoA",
  "2, perché ne entrano tre ma una si libera scindendo l'HMG-CoA",
  "4, perché due formano l'acetoacetil-CoA e due l'HMG-CoA",
  "6, perché ne servono due per ogni condensazione e scissione",
  ], 2,
  "Due acetil-CoA formano l'acetoacetil-CoA, un terzo dà l'HMG-CoA; l'HMG-CoA liasi libera acetoacetato e riforma un acetil-CoA. Il bilancio netto è di 2 acetil-CoA per acetoacetato (4 atomi di carbonio).",
  src=BII)

q("u1203-248", C, "h", "191", "Nei primi giorni di digiuno nel sangue aumenta molto più il β-idrossibutirrato dell'acetoacetato. Qual è la spiegazione più coerente?", [
  "Il β-idrossibutirrato si forma direttamente dall'HMG-CoA, senza acetoacetato",
  "L'acetoacetato viene tutto decarbossilato ad acetone ed espirato dal fegato",
  "Il cervello consuma solo acetoacetato e lascia nel sangue il β-idrossibutirrato",
  "Il rene riassorbe il β-idrossibutirrato e perde con le urine l'acetoacetato",
  "Il mitocondrio epatico è ricco di NADH dalla β-ossidazione e riduce l'acetoacetato",
  ], 4,
  "L'acetoacetato viene ridotto a D-β-idrossibutirrato da una reazione che usa NADH, abbondante nel mitocondrio epatico mentre la β-ossidazione è attiva; il cervello usa entrambi, riossidando il β-idrossibutirrato. Il ruolo del rapporto NADH/NAD⁺ non è nelle sbobine (Lehninger).",
  src=BII)

# ── Biochimica II: digestione e fabbisogno proteico (pp. 227–232) ──────────
C = "m8-digestione"

q("u1203-250", C, "m", "231", "Quale ormone stimola il pancreas a secernere il bicarbonato che neutralizza il chimo acido?", [
  "Colecistochinina", "Secretina", "Gastrina", "Grelina", "Insulina"], 1,
  "La secretina, liberata dal duodeno quando arriva il chimo acido, stimola il pancreas a secernere bicarbonato, che porta il pH intorno a 8, adatto alle proteasi pancreatiche (non è nelle sbobine, Lehninger).",
  note="Sbobina di Biochimica II, p. 231: c'è scritto che la colecistochinina «favorisce il nuovo pH dell'intestino» e i sali biliari compaiono tra gli ormoni. Il bicarbonato pancreatico è stimolato dalla secretina; la CCK stimola la secrezione degli enzimi pancreatici e la contrazione della colecisti; i sali biliari non sono ormoni (Lehninger).",
  src=BII)

q("u1203-251", C, "a", "232", "Secondo la sbobina, quale apporto proteico giornaliero serve a un atleta agonista di 70 kg?", [
  "Circa 70–84 g", "Circa 56 g", "Circa 140–175 g", "Circa 35–42 g", "Circa 210 g"], 0,
  "Per l'attività sportiva intensa la sbobina indica 1–1,2 g/kg al giorno, circa il 20% in più degli 0,8 g/kg dell'adulto: 70 × 1–1,2 = 70–84 g. 56 g è il fabbisogno di un adulto sedentario dello stesso peso.",
  src=BII)

q("u1203-252", C, "a", "232", "Durante un digiuno, da dove vengono gli amminoacidi usati per la gluconeogenesi?", [
  "Da un deposito di amminoacidi liberi accumulato nel fegato",
  "Dalla demolizione di proteine muscolari come actina e miosina",
  "Dalle proteine plasmatiche, che fanno da riserva di amminoacidi",
  "Dagli acidi grassi, che il fegato trasforma per transaminazione",
  "Dal glicogeno muscolare, che contiene amminoacidi legati",
  ], 1,
  "Non esistono depositi di amminoacidi: le proteine sono tutte strutturali o funzionali. Dopo i pasti gli amminoacidi liberi sono pochissimi; quando servono alla gluconeogenesi si demoliscono proteine muscolari come miosina e actina.",
  src=BII)

q("u1203-253", C, "a", "230", "Un paziente assume da mesi omeprazolo. Che cosa succede alla digestione delle proteine?", [
  "Si blocca del tutto, perché senza HCl non si attiva neanche la tripsina",
  "Lo stomaco attiva più pepsina, perché la pompa H⁺/K⁺ frena il pepsinogeno",
  "Le proteine passano intatte nel sangue, perché manca la denaturazione acida",
  "La gastrina non si forma più e il pancreas smette di secernere proteasi",
  "Lo stomaco attiva meno pepsina e denatura meno, ma il pancreas completa",
  ], 4,
  "L'omeprazolo inibisce la pompa H⁺/K⁺ della cellula parietale: meno acido significa meno attivazione del pepsinogeno e meno denaturazione. La tripsina però è attivata dall'enteropeptidasi intestinale, e le proteasi pancreatiche a pH circa 8 completano la digestione.",
  src=BII)

"""Domande d'esame proposte a lezione, deduplicate e risolte sulle sbobine -> data/exam.json.
ans = indice 0-3 della risposta giusta; opzioni nell'ordine originale.
times = in quanti gruppi di foto compare; pending = risposta da confermare (esclusa dal feed)."""
import json, os

Q = []
def q(id, topic, page, text, opts, ans, why, note=None, times=1, pending=False, src="Biochimica II"):
    Q.append(dict(id=id, topic=topic, page=page, src=src, q=text, opts=opts, ans=ans, why=why, note=note, times=times, pending=pending))

# ---------------- Termodinamica e ATP ----------------
q("eq", "m1-termodinamica", "10–12", "La definizione migliore per una reazione vicina all'equilibrio è:",
  ["avviene sempre con una variazione di energia libera", "ha una variazione di energia libera vicina a zero",
   "di solito è un punto di controllo di una via metabolica", "avviene molto lentamente"], 1,
  "Vicino all'equilibrio ΔG ≈ 0: la reazione è reversibile e il verso dipende solo dalle concentrazioni. I punti di controllo sono invece le reazioni con ΔG molto negativo.", times=2)
q("dg-dg0", "m1-termodinamica", "11–12", "Il ΔG differisce dal ΔG°' quando si ha:",
  ["una variazione della concentrazione di enzima", "una variazione della concentrazione degli ioni divalenti",
   "una variazione del Keq", "una diversa concentrazione dei reagenti e prodotti"], 3,
  "ΔG = ΔG°' + RT ln([prodotti]/[reagenti]): cambia con le concentrazioni. L'enzima cambia solo la velocità e la Keq è una costante.", times=2)
q("atp-ph", "m1-atp", "15", "L'energia libera standard della scissione dell'ATP in ADP e fosfato è −30 kJ/mole. Al pH fisiologico questo valore:",
  ["diviene più negativo", "diviene più positivo", "resta invariato", "dipende dalla concentrazione del magnesio"], 0,
  "Più alto è il pH, più l'idrolisi è favorita: a pH 7,4 il ΔG scende sotto −30 kJ/mol. Il magnesio stabilizza l'ATP, ma la domanda chiede l'effetto del pH.", times=2)
q("atp-legami", "m1-atp", "14, 25", "Quale di questi legami non è presente nell'ATP?",
  ["N-glicosidico", "Emiacetalico", "Fosfodiestere", "Fosfoestere"], 2,
  "Nell'ATP ci sono il legame N-glicosidico (adenina–ribosio), il fosfoestere (ribosio–fosfato α) e due fosfoanidridici. Il fosfodiestere lega i nucleotidi negli acidi nucleici.",
  note="Sbobina di Biochimica II, p. 25: dice che il legame emiacetalico si trova «nel ribosio e nell'ATP». Nell'ATP il C1' del ribosio è legato all'adenina, quindi è un N-glicoside e non più un emiacetale. All'esame la risposta attesa resta fosfodiestere.", times=2)
q("slp-def", "m1-atp", "19, 44", "Che cos'è la fosforilazione dell'ATP a livello del substrato?",
  ["Il trasferimento del fosfato in gamma dell'ATP ad una molecola con formazione di un legame estere",
   "La formazione dell'ATP dall'ADP e Pi mediante riossidazione del NADH", "L'idrolisi dell'ATP",
   "La formazione dell'ATP dall'ADP e Pi mediante energia rilasciata dalla scissione di un composto con un ΔG°' minore di −30 kJ/mole"], 3,
  "Un composto con potenziale di trasferimento più alto dell'ATP (1,3-BPG, PEP) cede il fosfato all'ADP. La B è la fosforilazione ossidativa, la A una normale reazione chinasica.", times=2)
q("ndpk", "m1-atp", "17–18", "Quale di queste affermazioni è falsa riguardo alla nucleotide difosfato chinasi?",
  ["Trasferisce il fosfato in gamma da un trinucleotide ad un dinucleotide", "Ha un'energia libera standard vicina allo zero",
   "La sua azione favorisce i processi catabolici", "La reazione dipende dal consumo degli NTP"], 2,
  "Forma GTP, UTP e CTP per le biosintesi (proteine, zuccheri, lipidi): favorisce l'anabolismo. Ha ΔG°' ≈ 0 e va avanti perché gli NTP vengono consumati. «Trinucleotide/dinucleotide» sta per nucleoside trifosfato/difosfato.", times=2)
q("carica", "m1-atp", "16–17", "In una cellula le concentrazioni di ATP ed ADP sono equivalenti e quella dell'AMP è trascurabile. In queste condizioni:",
  ["Prevarrà il catabolismo", "Prevarrà l'anabolismo", "I due processi sono equivalenti", "Il ΔG°' di idrolisi aumenta"], 0,
  "Carica energetica = ([ATP] + ½[ADP]) / ([ATP] + [ADP] + [AMP]) = 1,5/2 = 0,75. Sotto il valore normale di 0,9 aumentano le vie che generano ATP.", times=2)
q("no-atp", "m2-ingresso", "32–33", "Quale di questi processi non richiede ATP?",
  ["Fosforilazione del glucosio", "Trasporto del glucosio dal sangue alle cellule", "Pompa sodio potassio", "Pompa del calcio"], 1,
  "I GLUT fanno diffusione facilitata secondo gradiente. Esochinasi, Na⁺/K⁺-ATPasi e Ca²⁺-ATPasi consumano ATP.",
  note="Sbobina di Biochimica II, p. 32: l'SGLT1 (scritto «SGLUT1») è descritto prima come «trasportatore attivo che utilizza ATP» e poi come simporto senza ATP. È un trasporto attivo secondario: l'ATP lo consuma la pompa Na⁺/K⁺, non l'SGLT1.", times=2)
q("legami-energia", "m1-atp", "19–20", "Ordina per energia libera, dalla più positiva alla più negativa, la scissione di: fosfoguanidinico della creatina fosfato (A), fosfoestere (B), tioestere (C), fosfoanidridico (D).",
  ["A-B-C-D", "B-D-C-A", "C-D-B-A", "B-C-A-D"], 1,
  "ΔG°' di idrolisi: fosfoestere (es. glucosio 6-P) ≈ −14 kJ/mol, fosfoanidridico dell'ATP ≈ −30, tioestere dell'acetil-CoA −31,4, fosfocreatina ≈ −43.")

# ---------------- Ossidoriduzioni e legami ----------------
q("pk-base", "m1-coenzimi", "24", "La base B ha un pK pari a 9,0. A pH 9,0 in soluzione si avrà:",
  ["Uguale concentrazione di B e B⁻", "Uguale concentrazione di B e B⁺", "Prevalenza della forma B", "Prevalenza della forma B⁺"], 1,
  "A pH = pK le due forme sono in uguale concentrazione. La base B accetta un protone e diventa BH⁺ (B⁺).", times=2)
q("etanolo-nad", "m1-coenzimi", "53", "L'etanolo, in presenza degli enzimi necessari, reagisce con due molecole di NAD⁺. Il prodotto finale è:",
  ["Etano", "Acetaldeide", "Acetato", "Anidride carbonica"], 2,
  "Etanolo → acetaldeide (alcol deidrogenasi, 1 NAD⁺) → acetato (aldeide deidrogenasi, 1 NAD⁺).", times=2)
q("chetoacido", "m1-coenzimi", "23–24, 49", "La riduzione di un alfa-chetoacido produce:",
  ["un composto con un alcol primario e un gruppo aldeidico", "un composto con alcol secondario e un gruppo carbossilico",
   "un composto con un chetone ed un gruppo carbossilico", "un composto con due gruppi carbossilici"], 1,
  "Il chetone in α si riduce ad alcol secondario e il carbossile resta: piruvato → lattato.", times=2)
q("elettroni-glc", "m1-coenzimi", "22", "Quanti elettroni vengono persi per la completa ossidazione della molecola di glucosio ad anidride carbonica ed acqua?",
  ["8", "12", "24", "32"], 2,
  "Ogni carbonio del glucosio passa in media da 0 a +4: 6 × 4 = 24 elettroni, cioè le 12 coppie raccolte da 10 NADH e 2 FADH₂.")
q("ox-carbossile", "m1-coenzimi", "22", "Quale di queste affermazioni è vera riguardo l'ossidazione di un gruppo carbossilico?",
  ["Non è possibile", "Riguarda solo la forma deprotonata", "Viene rilasciato come CO₂", "È una reazione reversibile"], 2,
  "Il carbonio carbossilico è il più ossidato di una molecola organica: l'ultimo passaggio possibile è la sua eliminazione come CO₂, come nelle decarbossilazioni del ciclo di Krebs.")
q("elettroni-acoa", "m1-coenzimi", "22", "L'acetil-CoA (CH₃COSCoA) viene ossidato nel ciclo di Krebs a 2 molecole di CO₂. Quanti elettroni vengono persi nell'ossidazione?",
  ["2", "4", "6", "8"], 3,
  "I due carboni dell'acetile passano in totale da 0 a +8: 8 elettroni, raccolti da 3 NADH e 1 FADH₂ (4 coppie).")
q("c-secondario", "m1-coenzimi", "23", "Per ossidare un carbonio secondario saturo a chetone quali passaggi sono necessari?",
  ["Ossidazione NAD dipendente con aggiunta di una molecola d'acqua", "Idratazione seguita da un'ossidazione",
   "Ossidazione, idratazione ed un ulteriore ossidazione", "Non è possibile la trasformazione"], 2,
  "Ossidazione FAD-dipendente a doppio legame (succinato → fumarato), idratazione ad alcol secondario (→ malato), ossidazione NAD-dipendente a chetone (→ ossalacetato).")
q("no-acqua", "m1-coenzimi", "25", "Quale tra questi legami non richiede la perdita di una molecola d'acqua per la sua formazione?",
  ["Estere", "Fosfoanidridico", "Emiacetalico", "Glicosidico"], 2,
  "L'emiacetale si forma per addizione dell'OH al carbonile (C5–OH sul C1 del glucosio). Estere, fosfoanidride e glicoside sono condensazioni.")

# ---------------- Enzimologia ----------------
q("glc-fru", "m1-enzimologia", "23, 40", "La trasformazione da glucosio a fruttosio è catalizzata da:",
  ["Idrolasi", "Ossidoreduttasi", "Chinasi", "Isomerasi"], 3,
  "Glucosio (aldoso) e fruttosio (chetoso) sono isomeri: la conversione non cambia lo stato di ossidazione (es. fosfoesoso isomerasi, G6P → F6P).", times=2)
q("idrolasi", "m1-enzimologia", "31", "Quali di questi enzimi appartiene alla classe delle idrolasi?",
  ["Proteasi", "Amilasi", "Lipasi", "Tutte e tre"], 3, "Proteasi, amilasi e lipasi scindono legami usando l'acqua: sono tutte idrolasi.")
q("es-saturante", "m1-enzimologia", "27", "Se in una reazione enzimatica tutto l'enzima è nella forma ES vuol dire che:",
  ["Il substrato è uguale alla KM", "La concentrazione dell'enzima è uguale a quella del substrato", "Si è raggiunta metà della Vmax", "Il substrato è saturante"], 3,
  "Con tutto l'enzima legato come ES si lavora a Vmax: il substrato è saturante.")
q("primaria", "m1-enzimologia", "25", "In quale livello di struttura di una proteina non intervengono legami deboli?",
  ["Primaria", "Secondaria", "Terziaria", "Quaternaria"], 0,
  "La primaria è la sequenza unita da legami peptidici covalenti. Secondaria, terziaria e quaternaria dipendono da legami deboli (idrogeno, ionici, idrofobici).",
  src="Biochimica I")
q("piu-enzima", "m1-enzimologia", "27", "In una reazione enzimatica un ulteriore aumento dell'enzima provoca:",
  ["Aumento della KM", "Aumento della Vmax", "Diminuzione della KM", "Aumento della kcat"], 1,
  "Vmax = k₂[E]: cresce con l'enzima. KM e kcat sono costanti.")
q("km-unita", "m1-enzimologia", "27", "Le dimensioni della KM sono:", ["s⁻¹", "M", "s M⁻¹", "M⁻¹"], 1,
  "La KM è la concentrazione di substrato a cui v = ½ Vmax: si misura in M.")
q("k05-neg", "m1-enzimologia", "28", "La K0,5 (KM apparente) di un enzima allosterico, in presenza di un effettore allosterico negativo:",
  ["Non subisce variazioni", "Diminuisce", "Aumenta", "Dipende dalla concentrazione del substrato"], 2,
  "L'effettore negativo sposta l'equilibrio verso T: la sigmoide va a destra e la K0,5 aumenta.", times=2)
q("t-r", "m1-enzimologia", "28", "In un enzima allosterico la transizione dalla forma T alla forma R è inibita da:",
  ["Effettore omotropico positivo", "Effettore eterotropico negativo", "Effettore eterotropico positivo", "Gli effettori allosterici non hanno influenza"], 1,
  "Un effettore negativo sposta l'equilibrio verso T, quindi ostacola il passaggio a R; eterotropico vuol dire diverso dal substrato (es. il CTP sull'aspartato transcarbamilasi). Gli effettori positivi, omotropici (il substrato stesso) o eterotropici (es. l'ATP), favoriscono invece la forma R.")
q("s-km", "m1-enzimologia", "27", "Quando la concentrazione di substrato è uguale alla KM:",
  ["La velocità è uguale alla velocità massima", "Tutto l'enzima è legato al substrato", "La velocità è metà della velocità massima", "Diminuisce la formazione del prodotto"], 2,
  "È la definizione di KM: la concentrazione di substrato a cui v = ½ Vmax.")
q("serina", "m1-enzimologia", "29", "Quale tra questi residui aminoacidici si può trovare nel sito di fosforilazione di una proteina substrato di una protein chinasi?",
  ["Fenilalanina", "Serina", "Aspartato", "Lisina"], 1, "Le protein chinasi fosforilano l'OH di serina e treonina (e tirosina).")
q("lento", "m1-enzimologia", "30", "Tra i meccanismi di regolazione, quale tra questi rientra in un meccanismo lento?",
  ["Controllo allosterico", "Espressione dell'enzima", "Fosforilazione dell'enzima", "Nessuno dei tre"], 1,
  "Allosteria e fosforilazione sono rapide. Cambiare la quantità di enzima (sintesi o degradazione) richiede ore.")
q("acqua-sub", "m1-enzimologia", "146", "Quali tra questi enzimi ha l'acqua come substrato?",
  ["Isomerasi", "Chinasi", "Ossidoreduttasi (deidrogenasi)", "Fosfatasi"], 3,
  "La fosfatasi idrolizza l'estere fosforico (es. glucosio 6-fosfatasi). Le chinasi usano ATP, le deidrogenasi NAD/FAD.")
q("mutasi", "m1-enzimologia", "45", "Enzimi che trasferiscono gruppi sostituenti in posizioni diverse della stessa molecola si chiamano:",
  ["Isomerasi", "Fosforilasi", "Chinasi", "Mutasi"], 3, "Le mutasi spostano un gruppo nella stessa molecola: 3-fosfoglicerato → 2-fosfoglicerato.")

# ---------------- Ingresso del glucosio ----------------
q("glut-fegato", "m2-ingresso", "32–33", "Quali sono i trasportatori di glucosio nell'epatocita?", ["GLUT1", "GLUT2", "GLUT3", "GLUT4"], 1,
  "GLUT2: fegato, pancreas e membrana basolaterale dell'enterocita. Kt 17 mM, alta capacità: lavora dopo i pasti.")
q("amilasi", "m2-ingresso", "31", "È maggiore il glucosio rilasciato per unità di tempo dall'alfa-amilasi dall'amilosio o dall'amilopectina?",
  ["È equivalente", "Amilosio", "Amilopectina", "Per rispondere c'è bisogno dei valori di KM per i due substrati"], 2,
  "Da confermare.", pending=True)
q("glut4", "m2-ingresso", "33, 35", "In quali tra queste cellule l'insulina permette il trasferimento sulla superficie dei trasportatori GLUT4?",
  ["Neuroni", "Globuli rossi", "Epatociti", "Adipociti"], 3, "GLUT4: muscolo scheletrico, cuore e tessuto adiposo.")
q("glut-entero", "m2-ingresso", "32", "Quale trasportatore del glucosio si trova sulla membrana basolaterale degli enterociti?", ["GLUT1", "GLUT2", "GLUT3", "GLUT4"], 1,
  "Dal lume il glucosio entra con l'SGLT1, verso il sangue esce con il GLUT2 basolaterale.")
q("glut-bidir", "m2-ingresso", "33", "I trasportatori GLUT sono:",
  ["unidirezionali", "bidirezionali", "possono assumere una sola conformazione", "sono tutti sotto controllo ormonale"], 1,
  "Diffusione facilitata: il verso dipende solo dal gradiente (il fegato a digiuno libera glucosio con il GLUT2). Hanno due conformazioni, T1 e T2, e solo il GLUT4 è sotto controllo ormonale.")
q("glut-tumore", "m2-ingresso", "64 e seguenti (pagine non numerate, effetto Warburg)", "In una cellula tumorale aumenta l'espressione di GLUT. Si tratterà di:", ["GLUT1", "GLUT2", "GLUT3", "GLUT4"], 0,
  "Nelle cellule tumorali il fattore HIF è attivo anche con l'ossigeno e fa trascrivere enzimi glicolitici, LDH e trasportatori: soprattutto il GLUT1, ad alta affinità, che lavora già a glicemia basale (effetto Warburg).",
  note="La sbobina cita sia GLUT1 sia GLUT3 tra i geni attivati da HIF: la risposta attesa è GLUT1. Se a lezione è stato detto diversamente, fallo presente segnalandolo.")
q("gr-postprandiale", "m2-ingresso", "33–34", "Ai valori di glicemia post-prandiale, la velocità di ingresso del glucosio nel globulo rosso:",
  ["Aumenta", "Diminuisce", "Resta invariata", "Resta invariata ma aumenta la concentrazione"], 0,
  "Da confermare.", pending=True)
q("gr-insulina", "m2-ingresso", "33", "Quale di queste cellule non ha il recettore per l'insulina?",
  ["Epatocita", "Miocita", "Adipocita", "Globulo rosso"], 3,
  "Il globulo rosso prende il glucosio con il GLUT1, indipendente dall'insulina. Esistono pochi recettori anche sugli eritrociti, ma la risposta attesa è questa.")
q("insulina-sec", "m2-ingresso", "34", "Quali di questi eventi non è coinvolto nella secrezione dell'insulina?",
  ["Fosforilazione del glucosio per opera della glucochinasi", "Fosforilazione ossidativa", "Ingresso di ioni potassio", "Ingresso del calcio"], 2,
  "L'ATP chiude i canali del K⁺: il potassio smette di uscire, la membrana si depolarizza, entra Ca²⁺ e partono le vescicole di insulina.")
q("glut1-neonati", "m2-ingresso", "33", "Quali di questi eventi è più probabile che avvengano in neonati che presentano mutazioni del gene che codifica per GLUT1? (E come intervenire?)",
  ["Ipoglicemia", "Problemi neurologici", "Insufficienza renale", "Insufficienza cardiaca"], 1,
  "Il GLUT1 porta il glucosio oltre la barriera ematoencefalica: il deficit dà convulsioni e ritardo dello sviluppo con glicemia normale. Si interviene con la dieta chetogenica, perché i corpi chetonici entrano nel cervello con altri trasportatori.",
  note="Il nome della sindrome (deficit di GLUT1) e la dieta chetogenica non sono nelle sbobine.")
q("glut-placenta", "m2-ingresso", None, "Quale trasportatore del glucosio vi aspettate di trovare nelle cellule della placenta?", ["GLUT1", "GLUT2", "GLUT3", "GLUT4"], 0,
  "Nella placenta il trasportatore principale è il GLUT1: come nella barriera ematoencefalica, deve far passare glucosio già a glicemia basale.",
  note="Non è nelle sbobine (Lehninger).")
q("peptide-c", "m2-ingresso", "36", "Un paziente con iperglicemia presenta nel sangue valori normali del peptide C originato dal taglio della proinsulina. Questo dato indica che:",
  ["L'insulina non viene prodotta dalle cellule del pancreas", "Il muscolo non espone i GLUT4 in risposta all'insulina",
   "Il trasporto del glucosio nel fegato è rallentato", "La glucochinasi delle cellule β non riconosce il glucosio"], 1,
  "Peptide C normale = l'insulina viene prodotta. L'iperglicemia dipende dall'insulino-resistenza: l'insulina c'è, ma i GLUT4 non vengono portati sulla membrana del muscolo. Se la glucochinasi delle cellule β non funzionasse, calerebbero insulina e peptide C.",
  note="Domanda presa dalla foto di un compito: un'opzione era illeggibile ed è stata sostituita, e la risposta giusta è stata riformulata (nel compito: «l'insulina non trasporta i GLUT4 sulle membrane delle cellule muscolari»). Per questo non porta il segno «Verificata».")

# ---------------- Fosforilazione del glucosio ----------------
q("glc-atp", "m2-fosforilazione", "37, 40", "Nella reazione: Glucosio + ATP → Glucosio 6P + ADP",
  ["Il fosfato in alfa dell'ATP è trasferito al glucosio", "La scissione dell'ATP spinge la reazione verso destra", "Si forma un legame anidridico", "Il ΔG°' è ampiamente positivo"], 1,
  "Viene trasferito il fosfato γ e si forma un fosfoestere. La reazione è accoppiata all'idrolisi dell'ATP, che rende il ΔG negativo.", times=2)
q("glucochinasi", "m2-fosforilazione", "37", "Quale delle seguenti affermazioni è vera per la glucochinasi?",
  ["È un enzima ubiquitario", "Trasforma il glucosio in glucosio 1-P", "Ha una KM superiore a quella dell'esochinasi", "Forma un legame fosfoanidridico tra il glucosio ed il fosfato"], 2,
  "La glucochinasi (esochinasi IV) è solo in fegato e pancreas, ha una KM circa 100 volte più alta dell'esochinasi e forma glucosio 6-P con un fosfoestere.")
q("g6p-falsa", "m2-fosforilazione", "38, 65", "Quale tra queste affermazioni non è vera per il glucosio 6P?",
  ["È il precursore del ribosio", "Può essere immagazzinato sotto forma di glicogeno", "Passa liberamente nel mitocondrio", "Nell'epatocita può essere convertito in glucosio"], 2,
  "La membrana mitocondriale interna è impermeabile: il G6P resta nel citosol. Dà ribosio (pentoso fosfati), glicogeno e, nel fegato, glucosio libero (glucosio 6-fosfatasi).")

# ---------------- Glicolisi ----------------
q("bilancio-g6p", "m2-glicolisi", "47", "Il bilancio della glicolisi a partire dal glucosio-6P dà:",
  ["La riduzione di una molecola di NAD⁺", "La produzione di anidride carbonica", "Un aumento del pH", "La formazione di 3 molecole di ATP"], 3,
  "Partendo dal G6P non si spende l'ATP dell'esochinasi: 4 prodotti − 1 (PFK1) = 3 ATP. Si riducono 2 NAD⁺, non si forma CO₂ e il pH scende.")
q("glut5", "m2-glicolisi", "64 e seguenti (pagine non numerate)", "Le cellule testicolari posseggono trasportatori GLUT5. Quanti ATP si formano nella glicolisi?", ["1", "2", "3", "4"], 1,
  "Il GLUT5 trasporta fruttosio. Nel muscolo il fruttosio diventa fruttosio 6-P con l'esochinasi; nel fegato fruttosio 1-P con la fruttochinasi, poi DHAP e gliceraldeide. In entrambi i casi il bilancio è di 2 ATP netti per esoso (4 prodotti, 2 spesi).",
  note="Sbobina di Biochimica II, pagine non numerate dopo p. 64: la triosio chinasi fosforila la gliceraldeide a «gliceraldeide 2-fosfato». Il prodotto è la gliceraldeide 3-fosfato, come mostra anche la figura accanto.")
q("gapdh-legame", "m2-glicolisi", "43", "Durante la catalisi della gliceraldeide 3P deidrogenasi quale legame non si forma?",
  ["Fosfoanidridico", "Tioemiacetale", "Fosfoestere", "Tioestere"], 2,
  "Si formano il tioemiacetale (Cys–aldeide), il tioestere dopo l'ossidazione e il fosfoanidridico misto dell'1,3-BPG. Il fosfoestere in C3 c'era già nella GA3P.",
  note="Sbobina di Biochimica II, p. 43: il meccanismo dice che va al NAD⁺ «l'H⁺ sotto forma di idruro» e che «la riduzione» trasforma l'aldeide. Va al NAD⁺ un idruro (H⁻), l'aldeide si ossida e si forma il tioestere con la cisteina.")
q("gapdh-cys", "m2-glicolisi", "43", "Quale residuo aminoacidico è coinvolto nella catalisi della gliceraldeide 3-fosfato deidrogenasi?",
  ["Serina", "Cisteina", "Lisina", "Metionina"], 1, "Il gruppo SH della cisteina attacca l'aldeide; per questo lo iodoacetato, che lo alchila, blocca la glicolisi.")
q("gapdh-nadh", "m2-glicolisi", "43", "Nella reazione GA3P + Pi + NAD⁺ ⇌ 1,3-BPG + NADH + H⁺, un aumento del NADH produce:",
  ["Una diminuzione del NAD⁺", "Un aumento della GA3P", "Una diminuzione del pH", "Nessun cambiamento"], 1,
  "Più NADH sposta l'equilibrio a sinistra (Le Chatelier): si riforma GA3P e aumenta il NAD⁺.")
q("slp-reazione", "m2-glicolisi", "44", "Quale delle seguenti reazioni è una fosforilazione a livello del substrato?",
  ["Conversione della gliceraldeide in 1,3 bisfosfoglicerato", "Conversione del 1,3 bisfosfoglicerato in 3-fosfoglicerato", "Formazione del 2-fosfoglicerato", "Formazione del fosfoenolpiruvato"], 1,
  "La fosfoglicerato chinasi: l'1,3-BPG cede il fosfato all'ADP. L'altra della glicolisi è la piruvato chinasi.")
q("dg-negativo", "m2-glicolisi", "47", "Quale delle seguenti reazioni della glicolisi procede con un ΔG negativo?",
  ["Conversione del glucosio 6P in fruttosio 6P", "Reazione della gliceraldeide 3 fosfato deidrogenasi", "Reazione dell'enolasi", "Reazione della piruvato chinasi"], 3,
  "Le tre reazioni con ΔG fortemente negativo sono esochinasi/glucochinasi, PFK1 e piruvato chinasi. Le altre sono vicine all'equilibrio.", times=2)
q("bpg-falsa", "m2-glicolisi", "43–44", "Quale di queste affermazioni è falsa per l'1,3 bisfosfoglicerato?",
  ["Contiene un legame fosfoanidridico", "Contiene un legame fosfoesterico", "È meno ossidato del 3-fosfoglicerato", "Ha un potenziale di trasferimento maggiore dell'ATP"], 2,
  "1,3-BPG e 3-fosfoglicerato hanno lo stesso stato di ossidazione (C1 a livello di acido): la fosfoglicerato chinasi sposta solo il fosfato.")
q("non-glicolisi", "m2-glicolisi", "39", "Quali tra questi composti non partecipa alla glicolisi?",
  ["Esteri fosforici", "Esosi", "Acidi dicarbossilici", "Fosfoanidridi"], 2,
  "Nella glicolisi ci sono esosi, esteri fosforici e fosfoanidridi (ATP, 1,3-BPG). Gli acidi dicarbossilici (malato, ossalacetato, succinato) sono del ciclo di Krebs.")
q("doppio-legame", "m2-glicolisi", "45", "Quale dei seguenti composti della glicolisi ha un doppio legame?",
  ["2-fosfoglicerato", "Fosfoenolpiruvato", "Fruttosio 1,6-bisfosfato", "Piruvato"], 1,
  "Il PEP ha un doppio legame C=C (forma enolica). Carbossili e chetoni hanno C=O, ma la domanda intende il doppio legame tra carboni.")
q("ga3p-fbp", "m2-glicolisi", "41", "Una soluzione contiene gliceraldeide 3-P. Quali enzimi bisogna aggiungere per formare fruttosio 1,6 bisfosfato?",
  ["Gliceraldeide 3-P deidrogenasi + aldolasi", "Gliceraldeide 3-P deidrogenasi + aldolasi + triosofosfato isomerasi",
   "Triosofosfato isomerasi + diidrossiacetone 3-P deidrogenasi", "Aldolasi + triosofosfato isomerasi"], 3,
  "La trioso fosfato isomerasi forma DHAP da una parte della GA3P, poi l'aldolasi (reversibile) condensa DHAP + GA3P in FBP.")
q("fbp-f6p", "m2-glicolisi", "41, 146", "Una soluzione contiene gliceraldeide 3-P, aldolasi e triosofosfato isomerasi, quindi si forma fruttosio 1,6-bisfosfato. Quale ulteriore enzima della via glicolitica, aggiunto, permetterà la formazione del fruttosio 6-P?",
  ["Nessuno", "Bastano quelli presenti", "Fosfofruttochinasi 1", "Fosfoesoso isomerasi"], 0,
  "Per FBP → F6P serve la fruttosio 1,6-bisfosfatasi, che è della gluconeogenesi. La PFK1 è irreversibile e la fosfoesoso isomerasi agisce su F6P/G6P.",
  note="Nel foglio la domanda dice «alla soluzione precedente»: qui è collegata a quella sulla gliceraldeide 3-P. Se a lezione la soluzione era un'altra, fallo presente segnalandolo.")

# ---------------- Fermentazioni ----------------
q("ferm-irrev", "m2-fermentazioni", "53", "La fermentazione etanolica non è un processo reversibile. Perché?",
  ["Perché avviene in due tappe", "Non ci sono nei microrganismi gli enzimi per le reazioni inverse", "La prima tappa della fermentazione alcolica è una decarbossilazione", "L'acetaldeide si ossida velocemente in acetato"], 2,
  "Piruvato → acetaldeide + CO₂: la decarbossilazione è irreversibile. La riduzione ad etanolo (alcol deidrogenasi) invece è reversibile.")
q("etanolo-vera", "m2-fermentazioni", "53", "Quale di queste affermazioni è vera per l'etanolo?",
  ["La conversione in acetato richiede 1 NADH", "La conversione in acetato richiede l'aldeide deidrogenasi", "In eccesso di etanolo, diminuisce la formazione di lattato", "È consigliabile assumere etanolo prima di una attività sportiva"], 1,
  "Etanolo → acetaldeide (alcol deidrogenasi) → acetato (aldeide deidrogenasi): si producono 2 NADH. L'NADH in eccesso spinge il piruvato a lattato, quindi il lattato aumenta.")
q("etanolo-falsa", "m2-fermentazioni", "53, 169", "Quale affermazione è falsa per l'etanolo?",
  ["Passa la barriera ematoencefalica", "La sua conversione in acetato avviene nel fegato", "La produzione di acido acetico è un processo fermentativo", "L'alcol deidrogenasi è un enzima costitutivo"], 2,
  "Nel fegato l'etanolo viene ossidato con NAD⁺: è un'ossidazione, non una fermentazione (che serve a riossidare NADH). L'alcol deidrogenasi è costitutiva; inducibile è il citocromo P450.")
q("ldh-fattore", "m2-fermentazioni", "49–52", "Quale dei seguenti fattori non è influente per la conversione del piruvato in lattato?",
  ["pH cellulare", "Consumo dell'ATP per la contrazione muscolare", "Velocità dell'ingresso del glucosio nella cellula", "Rapporto citoplasmatico NAD⁺/NADH"], 2,
  "Da confermare.", pending=True)
q("ldh-falsa", "m2-fermentazioni", "50", "Quale affermazione è falsa per la lattico deidrogenasi?",
  ["È un enzima a chiralità selettiva", "È sempre un omotetramero", "È un enzima dipendente dal pH", "È presente nei globuli rossi"], 1,
  "È un tetramero di subunità H e M: solo H4 e M4 sono omotetrameri, M3H, M2H2 e MH3 sono eterotetrameri.",
  note="Sbobina di Biochimica II, p. 49: c'è scritto che la LDH forma solo l'isomero «R». L'L-lattato è (S)-lattato.")
q("ldh1", "m2-fermentazioni", "50, 52", "La presenza nel sangue dell'isoenzima LDH1 può essere indice di:",
  ["Strappi muscolari", "Fragilità dei globuli rossi", "Infarto del miocardio", "Cirrosi epatica"], 2,
  "LDH1 = H4, isoenzima cardiaco: marker tardivo di infarto (circa 48 ore). Sale anche nell'emolisi, ma la risposta attesa è l'infarto.")
q("ldh-struttura", "m2-fermentazioni", "50", "Gli isoenzimi della lattato deidrogenasi differiscono per la KM. Quale livello della struttura proteica è responsabile della variazione?",
  ["Primaria", "Secondaria", "Terziaria", "Quaternaria"], 3, "Da confermare.", pending=True)
q("cori", "m2-fermentazioni", "51, 148", "Quale di queste condizioni deve essere soddisfatta dal fegato per il ciclo di Cori?",
  ["Deve essere attiva la via glicolitica", "Ci deve essere un alto rapporto NAD⁺/NADH", "Deve essere attiva la trasduzione del segnale dell'insulina", "Deve essere attiva la glucochinasi"], 1,
  "Il fegato ossida il lattato a piruvato con la LDH: serve molto NAD⁺. Glicolisi e glucochinasi devono essere ferme, perché si fa gluconeogenesi.")
q("anion-gap", "m2-fermentazioni", "52", "L'anion gap (AG) in biochimica clinica è dato da AG = [Na⁺] − ([Cl⁻] + [HCO₃⁻]). In presenza di lattato il valore dell'AG:",
  ["Rimane invariato", "Aumenta", "Diminuisce", "Si annulla"], 1,
  "Il lattato è un anione non misurato: il bicarbonato cala per tamponare l'H⁺, quindi l'AG aumenta (acidosi lattica ad anion gap aumentato).",
  note="L'anion gap non è nelle sbobine.")

# ---------------- Sistemi navetta ----------------
q("dhap-rid", "m2-navette", "54", "Quale composto si forma dalla riduzione NADH dipendente del diidrossiacetone fosfato?",
  ["Non può essere ridotto", "Gliceraldeide 3-P", "Un alfachetoacido", "Glicerolo fosfato"], 3,
  "Il chetone del DHAP si riduce ad alcol secondario: glicerolo 3-fosfato. È il primo passo della navetta del glicerolo fosfato.",
  note="Sbobina di Biochimica II, p. 54: chiama il glicerolo 3-fosfato «3-fosfoglicerolo (3-PG)». Non confonderlo con il 3-fosfoglicerato, che altrove è abbreviato 3-PG.", times=2)
q("navetta-fad", "m2-navette", "54", "Nel sistema navetta del glicerolo fosfato:",
  ["Il FADH₂ è ossidato dal diidrossiacetone fosfato", "Il NADH cede gli elettroni direttamente al FAD", "Il glicerolo fosfato è ossidato dal FAD", "Il FADH₂ cede gli elettroni direttamente all'ossigeno"], 2,
  "La glicerolo 3-fosfato deidrogenasi mitocondriale, FAD-dipendente, ossida il glicerolo fosfato a DHAP; il FADH₂ passa gli elettroni alla catena respiratoria (coenzima Q).")
q("navetta-atp", "m2-navette", "47, 54", "Se la riossidazione del NADH produce 2,5 ATP e quella del FADH₂ 1,5 ATP, quante ATP si formano in totale da glucosio a piruvato se il sistema navetta è quello del glicerolo fosfato?",
  ["3", "4", "5", "7"], 2, "2 ATP netti + 2 NADH citosolici che, con la navetta del glicerolo fosfato, diventano FADH₂: 2 + 2 × 1,5 = 5.")

# ---------------- Piruvato deidrogenasi, ciclo di Krebs, catena respiratoria (foto di novembre 2026) ----------------
q("fa-glucosio", "m2-pdh", "70–71, 181", "Un aumento della degradazione degli acidi grassi nel mitocondrio provoca:",
  ["Una diminuzione del flusso del ciclo di Krebs", "Una inibizione della citrato sintasi", "Una diminuzione del catabolismo del glucosio", "Un'attivazione della piruvato deidrogenasi"], 2,
  "La β-ossidazione produce acetil-CoA e NADH, che inibiscono la PDH; il citrato in eccesso esce nel citosol e inibisce la PFK1. Risultato: si risparmia glucosio. La PDH quindi è inibita, non attivata.",
  note="Il collegamento β-ossidazione → risparmio di glucosio (ciclo di Randle) non è spiegato in modo esplicito nelle sbobine: si ricava dalla regolazione di PDH e PFK1.")
q("pdh-lipoico", "m2-pdh", "66–71", "La conversione del piruvato in acetil CoA e CO₂:",
  ["è reversibile.", "richiede la partecipazione dell'acido lipoico.", "è attivata dalla fosforilazione del complesso della piruvato deidrogenasi da parte di una proteina chinasi in presenza di ATP.", "avviene nel citosol.", "dipende dal coenzima biotina."], 1,
  "Il lipoato è il braccio flessibile di E2. La reazione è irreversibile, avviene nella matrice, la fosforilazione da parte della PDH chinasi la inattiva e la biotina è il coenzima della piruvato carbossilasi.")
q("pdh-tiamina", "m2-pdh", "66, 73, 86", "Un neonato di un mese mostra anomalie del sistema nervoso e acidosi lattica. Il dosaggio enzimatico dell'attività della piruvato deidrogenasi (PDH) su estratti di fibroblasti cutanei in coltura mostra un'attività pari al 5% del livello normale quando la concentrazione della tiamina pirofosfato (TPP) è bassa (1 × 10⁻⁴ mM), e un'attività pari all'80% del normale quando la concentrazione della TPP è elevata (0,4 mM). Quale delle seguenti affermazioni riguardo al paziente è la più corretta?",
  ["Un livello elevato di lattato e di piruvato nel sangue sono segni chiari di una carenza di PDH.", "Ci si aspetta che il paziente presenti delle alterazioni nella degradazione degli acidi grassi.", "Questo paziente potrebbe trarre giovamento da una dieta ricca di carboidrati.", "Ci si può aspettare che la concentrazione di alanina nel sangue sia inferiore al normale.", "La somministrazione della tiamina dovrebbe ridurre la concentrazione del lattato nel siero e portare a un miglioramento del quadro clinico."], 4,
  "L'E1 mutato ha bassa affinità per la TPP: con molta TPP l'attività torna all'80%, quindi la tiamina ad alte dosi aiuta. Lattato e piruvato alti non sono specifici (anche ipossia), la β-ossidazione è normale, i carboidrati peggiorano l'acidosi e l'alanina sale (il piruvato si accumula).",
  note="Il caso clinico del deficit di PDH sensibile alla tiamina non è nelle sbobine (Lippincott); si ragiona su E1 e TPP.")
q("anapl", "m3-krebs", "87", "Una reazione anaplerotica può formare:",
  ["NADH", "Piruvato", "Ossalacetato", "GTP"], 2,
  "Le reazioni anaplerotiche riforniscono il ciclo di intermedi: la principale è piruvato → ossalacetato (piruvato carbossilasi).")
q("pc-biotina", "m3-krebs", "87, 143", "Quale delle seguenti affermazioni è vera per la piruvato carbossilasi?",
  ["E' un enzima citosolico", "Richiede la biotina", "E' regolato dal NADH", "Non si formano intermedi di reazione"], 1,
  "È mitocondriale, usa la biotina (si forma l'intermedio carbossibiotina) ed è attivata dall'acetil-CoA, non regolata dal NADH.")
q("acoa-allost", "m3-krebs", "48, 70, 87", "Di quale tra questi enzimi l'acetilCoA non è un effettore allosterico?",
  ["Piruvato deidrogenasi", "Citrato sintasi", "Piruvato chinasi", "Piruvato carbossilasi"], 1,
  "Per la citrato sintasi l'acetil-CoA è un substrato. Inibisce la PDH e la piruvato chinasi, attiva la piruvato carbossilasi.")
q("lattacidemia", "m3-krebs", "73, 86", "Quali di questi eventi producono una lattacidemia?",
  ["Deficit di tiamina", "Avvelenamento da arsenico", "Avvelenamento da mercurio", "Tutti e tre gli eventi"], 3,
  "Tutti bloccano la PDH: la tiamina (TPP) serve a E1, arsenico e mercurio legano i gruppi SH del lipoato. Il piruvato non ossidato diventa lattato.")
q("krebs-nadh", "m3-krebs", "84–85", "Quale delle seguenti condizioni fa diminuire l'ossidazione dell'acetil CoA attraverso il ciclo dell'acido citrico?",
  ["Un rapporto ATP/ADP basso.", "Un basso livello del NADH dovuto alla rapida ossidazione a NAD⁺ attraverso la catena respiratoria.", "Un rapporto NAD⁺/NADH basso.", "Una concentrazione elevata dell'AMP.", "Un rapporto GTP/GDP basso."], 2,
  "Con poco NAD⁺ le deidrogenasi del ciclo (isocitrato, α-chetoglutarato, malato DH) rallentano e il NADH le inibisce. Le altre condizioni segnalano bisogno di energia e accelerano il ciclo.")
q("krebs-3tappe", "m3-krebs", "81–83", "La seguente equazione è la somma di tre tappe del ciclo dell'acido citrico: A + B + FAD + H₂O ⇌ C + FADH₂ + NADH. Quale combinazione è corretta (Reagente A, Reagente B, Prodotto C)?",
  ["A: succinil CoA; B: GDP; C: succinato", "A: succinato; B: NAD⁺; C: ossalacetato", "A: fumarato; B: NAD⁺; C: ossalacetato", "A: succinato; B: NAD⁺; C: malato", "A: fumarato; B: GTP; C: malato"], 1,
  "Succinato → fumarato (FAD), fumarato + H₂O → malato, malato → ossalacetato (NAD⁺). Partendo dal fumarato mancherebbe il FAD.")
q("mito-falsa", "m2-navette", "54, 74", "Quale affermazione è falsa riguardo ai mitocondri?",
  ["Sono presenti in copie multiple all'interno della cellula", "La matrice mitocondriale contiene DNA", "La membrana mitocondriale interna è impermeabile agli ioni", "Il NADH può entrare all'interno della matrice"], 3,
  "La membrana interna è impermeabile al NADH: entrano solo i suoi elettroni, tramite le navette del glicerolo fosfato e del malato-aspartato.")
q("pila-nad", "m3-catena", "91–92", "La seguente reazione: NAD⁺ + 2H⁺ + 2e → NADH + H⁺ ha un ΔE°' di −0,32 V. Questo significa che in una pila ad idrogeno:",
  ["gli elettroni migrano verso la semicella che contiene NAD", "la pressione dell'H₂ diminuisce", "il pH della semicella ad idrogeno diminuisce", "nessuna delle tre"], 3,
  "Potenziale negativo: il NADH cede elettroni, che vanno verso l'elettrodo a idrogeno. Lì gli H⁺ si riducono a H₂: la pressione dell'H₂ aumenta e il pH sale. Quindi A, B e C sono tutte false.")
q("de-positivo", "m3-catena", "91–92, 99", "Se il ΔE°' è > 0 la reazione:",
  ["procederà verso destra", "la direzione dipenderà dalle concentrazioni delle specie", "procederà verso sinistra", "la reazione è all'equilibrio"], 0,
  "ΔG°' = −nFΔE°': con ΔE°' positivo il ΔG°' è negativo e la reazione è spontanea verso destra (in condizioni standard).",
  note="Risposta da confermare con quella data a lezione: in condizioni reali la direzione dipende anche dalle concentrazioni (equazione di Nernst), come per ΔG e ΔG°'. Se il docente ha indicato la B, segnalalo.")
q("pompe-h", "m3-catena", "93–99", "Quale di queste affermazioni è vera per le pompe protoniche?",
  ["Sono bidirezionali", "Sono presenti in tutti i complessi", "Sono attivate dall'energia ossidoriduttiva", "Depolarizzano la membrana mitocondriale interna"], 2,
  "I complessi I, III e IV pompano protoni sfruttando l'energia del trasferimento di elettroni. Il complesso II non pompa; il pompaggio è vettoriale (matrice → spazio intermembrana) e polarizza la membrana.")
q("fes", "m3-catena", "93, 96", "Le proteine ferro-zolfo sono:",
  ["componenti esclusivi dei complessi della catena respiratoria", "proteine che contengono sempre un motivo strutturale formato da 4 residui di cisteina", "proteine che contengono sempre ioni ferrosi", "hanno un ΔE°' inferiore a quello del NAD"], 1,
  "Secondo la sbobina le 4 cisteine sono sempre presenti; il ferro passa da Fe²⁺ a Fe³⁺ (non è sempre ferroso) e l'aconitasi del ciclo di Krebs ha un centro Fe-S (non sono esclusive della catena).",
  note="Sbobina di Biochimica II, p. 93: c'è scritto che le 4 cisteine «permangono sempre». Non è vero per la proteina di Rieske del complesso III (2 cisteine e 2 istidine, citata a p. 96). Risposta da confermare con quella data a lezione.", pending=True)
q("coq-falsa", "m3-catena", "93–96", "Quali tra queste affermazioni riguardo il coenzima Q è falsa?",
  ["E' ridotto dai complessi contenenti coenzimi flavinici", "Presenta una coda isoprenoide idrofobica", "Puo' assumere una forma semichinonica", "Riduce le proteine ferro-zolfo del complesso I"], 3,
  "Il Q riceve gli elettroni dai centri Fe-S del complesso I (e dai complessi con FAD), non li cede a loro. Ha 10 unità isopreniche e passa per il semichinone.")
q("flavinico", "m3-catena", "66, 87, 93", "Quali dei seguenti complessi/enzimi non contiene un derivato flavinico?",
  ["Glicerolo fosfato deidrogenasi mitocondriale", "Complesso I", "Piruvato carbossilasi", "Piruvato deidrogenasi"], 2,
  "La piruvato carbossilasi usa la biotina. Glicerolo fosfato DH mitocondriale (FAD), complesso I (FMN) e PDH (FAD su E3) contengono flavine.")
q("inib-c3", "m3-catena", "104", "Se un inibitore blocca il complesso III:",
  ["Il complesso 1 è ossidato", "Il complesso 2 è ridotto", "Il citocromo c è ridotto", "Il rapporto Q/QH2 è alto"], 1,
  "A monte del blocco i trasportatori restano ridotti (complessi I e II, QH₂ alto, quindi Q/QH₂ basso); a valle restano ossidati (citocromo c, complesso IV).")
q("c3-falsa", "m3-catena", "96–97", "Quali delle seguenti affermazioni è falsa riguardo al complesso III?",
  ["Serve a riossidare l'ubichinolo", "Contiene la proteina di Rieske", "Gli elettroni passano dal citocromo b_L al citocromo c₁", "I gruppi eme dei citocromi c1 e c vengono a stretto contatto"], 2,
  "Dal QH₂ un elettrone va alla proteina di Rieske → citocromo c₁ → citocromo c; l'altro va al citocromo b_L → b_H e torna a un Q (ciclo del Q). Il b_L non cede a c₁.")
q("ubichinone", "m3-catena", "93–95", "Una diminuita sintesi dell'ubichinone produrrà:",
  ["incremento del ciclo di Krebs", "aumento di lattato", "maggiore consumo di ossigeno", "aumento dell'attività della piruvato DH"], 1,
  "Senza Q la catena si blocca: il NADH non si riossida, Krebs e PDH rallentano, cala il consumo di O₂ e il piruvato viene ridotto a lattato.")

LEVELS = dict(
  eq="f", **{"dg-dg0": "f", "atp-ph": "m", "atp-legami": "m", "slp-def": "m", "ndpk": "a", "carica": "a", "no-atp": "f",
  "legami-energia": "l", "pk-base": "m", "etanolo-nad": "m", "chetoacido": "m", "elettroni-glc": "a", "ox-carbossile": "m",
  "elettroni-acoa": "a", "c-secondario": "a", "no-acqua": "m", "glc-fru": "f", "idrolasi": "f", "es-saturante": "f",
  "primaria": "f", "piu-enzima": "f", "km-unita": "m", "k05-neg": "m", "t-r": "m", "s-km": "f", "serina": "f", "lento": "f",
  "acqua-sub": "m", "mutasi": "f", "glut-fegato": "f", "amilasi": "a", "glut4": "f", "glut-entero": "f", "glut-bidir": "m",
  "glut-tumore": "a", "gr-postprandiale": "a", "gr-insulina": "m", "insulina-sec": "m", "glut1-neonati": "a",
  "glut-placenta": "m", "peptide-c": "m", "glc-atp": "m", "glucochinasi": "m", "g6p-falsa": "m", "bilancio-g6p": "a",
  "glut5": "a", "gapdh-legame": "l", "gapdh-cys": "m", "gapdh-nadh": "a", "slp-reazione": "f", "dg-negativo": "m",
  "bpg-falsa": "a", "non-glicolisi": "m", "doppio-legame": "m", "ga3p-fbp": "a", "fbp-f6p": "a", "ferm-irrev": "m",
  "etanolo-vera": "a", "etanolo-falsa": "a", "ldh-fattore": "a", "ldh-falsa": "m", "ldh1": "m", "ldh-struttura": "a",
  "cori": "m", "anion-gap": "a", "dhap-rid": "m", "navetta-fad": "m", "navetta-atp": "a",
  "fa-glucosio": "a", "pdh-lipoico": "f", "pdh-tiamina": "a", "anapl": "f", "pc-biotina": "f", "acoa-allost": "m",
  "lattacidemia": "m", "krebs-nadh": "m", "krebs-3tappe": "a", "mito-falsa": "f", "pila-nad": "a", "de-positivo": "m",
  "pompe-h": "m", "fes": "l", "coq-falsa": "m", "flavinico": "m", "inib-c3": "a", "c3-falsa": "l", "ubichinone": "a"})
for x in Q:
    x["level"] = LEVELS[x["id"]]
# Domande d'esame modificate rispetto al compito originale: niente spunta «Verificata»
UNVERIFIED = {"peptide-c"}
for x in Q:
    if x["id"] in UNVERIFIED:
        x["unverified"] = True

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "exam.json")
# Novembre 2026: quinta opzione per tutte le domande verificate (distrattori aggiunti, testo del docente invariato)
EXTRA = {
    "eq": "è sempre catalizzata da un enzima allosterico",
    "dg-dg0": "una variazione della temperatura di 1 °C",
    "atp-ph": "diventa uguale a zero",
    "atp-legami": "Fosfoanidridico",
    "slp-def": "La formazione dell'ATP dall'ADP e Pi grazie al gradiente protonico della membrana mitocondriale",
    "ndpk": "Usa come substrati nucleotidi di e trifosfati",
    "carica": "Si blocca la glicolisi",
    "no-atp": "Sintesi del glicogeno",
    "legami-energia": "D-B-A-C",
    "pk-base": "Prevalenza della forma BH⁻",
    "etanolo-nad": "Acetil-CoA",
    "chetoacido": "un composto con un alcol terziario e un gruppo carbossilico",
    "elettroni-glc": "6",
    "ox-carbossile": "Produce un gruppo aldeidico",
    "elettroni-acoa": "10",
    "c-secondario": "Una sola ossidazione NAD-dipendente",
    "no-acqua": "Peptidico",
    "glc-fru": "Mutasi",
    "idrolasi": "Solo proteasi e lipasi",
    "es-saturante": "L'enzima è inibito in modo competitivo",
    "primaria": "Nessuna: intervengono in tutti i livelli",
    "piu-enzima": "Diminuzione della Vmax",
    "km-unita": "M s⁻¹",
    "k05-neg": "Si annulla",
    "t-r": "La rimozione dell'effettore negativo",
    "s-km": "La velocità è un quarto della velocità massima",
    "serina": "Glicina",
    "lento": "Inibizione da prodotto",
    "acqua-sub": "Ligasi",
    "mutasi": "Epimerasi",
    "glut-fegato": "SGLT1",
    "amilasi": "Nessuna delle due: l'α-amilasi libera solo maltosio",
    "glut4": "Enterociti",
    "glut-entero": "SGLT1",
    "glut-bidir": "accoppiati al gradiente del sodio",
    "glut-tumore": "GLUT5",
    "gr-postprandiale": "Si annulla",
    "gr-insulina": "Fibroblasto",
    "insulina-sec": "Chiusura dei canali K⁺ ATP-dipendenti",
    "glut1-neonati": "Diabete neonatale",
    "glut-placenta": "GLUT5",
    "peptide-c": "Le cellule β producono troppa insulina",
    "glc-atp": "Il fosfato in beta dell'ATP è trasferito al glucosio",
    "glucochinasi": "È inibita dal glucosio 6-fosfato",
    "g6p-falsa": "Può entrare nella glicolisi",
    "bilancio-g6p": "La formazione di 2 molecole di ATP",
    "glut5": "5",
    "gapdh-legame": "Legame carbonio-idrogeno con il NAD⁺ (idruro)",
    "gapdh-cys": "Istidina",
    "gapdh-nadh": "Un aumento dell'1,3-BPG",
    "slp-reazione": "Conversione del fruttosio 6-P in fruttosio 1,6-bisfosfato",
    "dg-negativo": "Reazione della fosfoglicerato mutasi",
    "bpg-falsa": "Si forma nella reazione della GAPDH",
    "non-glicolisi": "Triosi fosfati",
    "doppio-legame": "Glucosio 6-fosfato",
    "ga3p-fbp": "Solo aldolasi",
    "fbp-f6p": "Esochinasi",
    "ferm-irrev": "L'etanolo viene subito eliminato dalla cellula",
    "etanolo-vera": "La conversione in acetaldeide richiede il FAD",
    "etanolo-falsa": "È ossidato soprattutto nel fegato dall'alcol deidrogenasi",
    "ldh-fattore": "Disponibilità di ossigeno nel muscolo",
    "ldh-falsa": "Usa il NADH come coenzima",
    "ldh1": "Insufficienza renale acuta",
    "ldh-struttura": "Nessuna: dipende dal coenzima",
    "cori": "Deve essere inattiva la glucosio 6-fosfatasi",
    "anion-gap": "Diventa negativo",
    "dhap-rid": "Glicerolo libero",
    "navetta-fad": "Il glicerolo fosfato è ossidato dal NAD⁺ mitocondriale",
    "navetta-atp": "6",
    "fa-glucosio": "Un'attivazione della fosfofruttochinasi 1",
    "anapl": "Acetil-CoA",
    "pc-biotina": "È inibita dall'acetil-CoA",
    "acoa-allost": "Piruvato deidrogenasi chinasi",
    "lattacidemia": "Nessuno dei tre eventi",
    "mito-falsa": "La membrana esterna è permeabile alle piccole molecole",
    "pila-nad": "il NAD⁺ della semicella viene ridotto a NADH",
    "de-positivo": "il ΔG°' della reazione sarà positivo",
    "pompe-h": "Consumano ATP per trasportare i protoni",
    "fes": "sono presenti solo nel complesso I",
    "coq-falsa": "Diffonde nel doppio strato della membrana interna",
    "flavinico": "Succinato deidrogenasi",
    "inib-c3": "Il complesso 4 è ridotto",
    "c3-falsa": "Pompa protoni nello spazio intermembrana",
    "ubichinone": "aumento della sintesi di ATP",
}
RENAME = {("idrolasi", "Tutte e tre"): "Proteasi, amilasi e lipasi", ("lento", "Nessuno dei tre"): "Nessuno di questi"}
for x in Q:
    x["opts"] = [RENAME.get((x["id"], o), o) for o in x["opts"]]
    if len(x["opts"]) == 5: assert x["id"] not in EXTRA, x["id"]; continue
    assert x["id"] in EXTRA, ("manca la quinta opzione", x["id"])
    assert EXTRA[x["id"]] not in x["opts"], x["id"]
    x["opts"].append(EXTRA[x["id"]])

json.dump(Q, open(out, "w"), ensure_ascii=False, indent=1)
print(len(Q), "domande,", sum(not x["pending"] for x in Q), "nel feed,", sum(x["pending"] for x in Q), "da confermare")

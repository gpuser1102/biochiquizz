"""Giro 2026-12-12, blocco 3 – Biologia molecolare, topic meno coperti: comunicazione cellulare e
connessine, recettori serin/treonin-chinasici, HER come bersaglio terapeutico, GPCR, via del cGMP,
asse ipotalamo-ipofisi, insulina, ANP, vitamina D3, olfatto, sintesi de novo delle purine, folato,
salvataggio, gotta, SCID, ribonucleotide reduttasi, antimetaboliti, epcidina.
La sbobina 2020-21 non ha numeri di pagina: il riferimento è la lezione (o la pagina degli appunti 2023/24)."""
from bank_common import q as _q

BI, BII, BM = "Biochimica I", "Biochimica II", "Biologia molecolare"


def q(*a, src=BM, **k):
    _q(*a, src=src, **k)


L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11 = (f"lezione {i}" for i in range(1, 12))


def A(p):
    return f"appunti 2023/24, p. {p}"


# ── Lezione 1: tipi di comunicazione ───────────────────────────────────────
C = "bm1-comunicazione"

q("u1212-201", C, "f", L1, "Com'è fatta una singola connessina, la subunità del connessone?", [
  "Da due α-eliche che formano da sole il poro",
  "Da sette α-eliche, come un recettore accoppiato a proteine G",
  "Da quattro α-eliche transmembrana antiparallele",
  "Da un foglietto β a barile che attraversa la membrana",
  "Da una sola α-elica, con un grande dominio extracellulare",
  ], 2,
  "Ogni connessina ha quattro α-eliche transmembrana, due loop extracellulari, un'ansa citoplasmatica, un N-terminale che regola il poro e una lunga coda C-terminale variabile; sei connessine formano un connessone.")

q("u1212-202", C, "h", L1, "Due cellule adiacenti formano una gap junction. Quale regione delle connessine permette ai due connessoni di agganciarsi tra loro?", [
  "L'ansa citoplasmatica, che si fonde con quella del connessone opposto",
  "I due loop extracellulari, che si affacciano sullo spazio tra le cellule",
  "Il dominio N-terminale, che sporge nello spazio tra le due cellule",
  "La coda C-terminale, che attraversa lo spazio intercellulare",
  "La seconda α-elica, che riveste il poro e lo prolunga fino all'altra cellula",
  ], 1,
  "I due emicanali si incontrano nello spazio intercellulare: l'attracco è mediato dai loop extracellulari, come dice anche lo schema della sbobina. L'ansa citoplasmatica e le estremità N- e C-terminali stanno nel citosol e servono alla regolazione.",
  note="Sbobina di Biologia molecolare, lezione 1 (e appunti 2023/24, p. 7): c'è scritto che le connessine formano la giunzione «fondendosi tra di loro utilizzando i loop citosolici»; la versione corretta è che l'aggancio tra i due connessoni avviene tramite i loop extracellulari (lo stesso schema della sbobina li indica come regioni che «regolano l'attracco dell'emicanale»).")

q("u1212-203", C, "f", L1, "In quale intervallo di concentrazione agisce tipicamente un segnale paracrino?", [
  "Tra 10⁻¹² e 10⁻⁹ M",
  "Tra 10⁻⁹ e 10⁻⁶ M",
  "Tra 10⁻⁶ e 10⁻³ M",
  "Tra 10⁻³ e 10⁻¹ M",
  "Tra 10⁻¹⁵ e 10⁻¹² M",
  ], 1,
  "Nel paracrino la cellula bersaglio è vicina e la concentrazione locale resta più alta che nell'endocrino (10⁻¹²–10⁻⁹ M): non serve un'affinità altissima. Il sinaptico arriva a 10⁻⁶–10⁻³ M.")

q("u1212-204", C, "m", A(8), "Quali processi controlla la segnalazione juxtacrina Notch–Delta secondo gli appunti?", [
  "La secrezione degli ormoni ipofisari e il loro feedback lungo",
  "La contrazione sincrona del miocardio tramite sinapsi elettriche",
  "La risposta immediata dei neuroni a neurotrasmettitori come l'acetilcolina",
  "L'asse destro-sinistro, lo sviluppo del cuore e le staminali adulte",
  "Il trasporto degli ormoni idrofobici legati alle proteine plasmatiche",
  ], 3,
  "Notch regola lo sviluppo embrionale (destino binario delle cellule nello sviluppo dell'asse destro-sinistro, sviluppo del cuore) e il mantenimento delle cellule staminali nell'adulto. Le sinapsi elettriche del miocardio passano invece per le gap junction.")

q("u1212-205", C, "f", L1, "Come viaggiano nel sangue gli ormoni idrofobici, come gli steroidi?", [
  "Liberi nel plasma, perché sono molto solubili",
  "Legati a proteine di trasporto plasmatiche",
  "Dentro vescicole rilasciate dalla ghiandola",
  "Sciolti nei globuli rossi, che li cedono ai tessuti",
  "Uniti in modo covalente all'albumina, che non li rilascia",
  ], 1,
  "Gli ormoni idrofili viaggiano liberi; quelli idrofobi, come gli steroidi, sono accompagnati da proteine di trasporto e vengono rilasciati vicino alla cellula bersaglio, dove attraversano la membrana.")

# ── Lezione 2: serin/treonin-chinasi e HER ─────────────────────────────────
q("u1212-206", "bm2-sertre", "a", L2, "Che cosa hanno in comune le Smad della via del TGF-β e le STAT della via Jak-Stat?", [
  "Sono chinasi citosoliche che fosforilano il recettore dopo il legame del ligando",
  "Sono proteine G monomeriche che scambiano GDP con GTP una volta attivate",
  "Sono fattori di trascrizione che, fosforilati, dimerizzano e vanno nel nucleo",
  "Sono adattatori come Grb2 che richiamano SOS e Ras sulla membrana",
  "Sono recettori nucleari che legano il ligando direttamente nel citosol",
  ], 2,
  "Entrambe sono regolatori della trascrizione: le Smad, fosforilate dal recettore serin/treonin-chinasico, formano eterodimeri ad alta affinità per il DNA; le STAT, legate al recettore fosforilato da Jak, dimerizzano. Poi migrano nel nucleo e attivano i geni bersaglio.")

C = "bm2-terapia"

q("u1212-207", C, "l", L2, "Da quale famiglia di geni sono codificati i recettori HER (HER1–HER4) bersaglio di trastuzumab e cetuximab?", [
  "Dai geni ras",
  "Dai geni c-myc",
  "Dai geni src",
  "Dai geni gsp",
  "Dai geni erbB",
  ], 4,
  "I recettori HER sono la famiglia erbB (ErbB1 = HER1/EGFR, ErbB2 = HER2, ErbB3, ErbB4), recettori tirosin-chinasici per fattori simili all'EGF. ras codifica la piccola proteina G a valle, gsp è la Gαs mutata.",
  note="Sbobina di Biologia molecolare, lezione 2 (e appunti 2023/24, p. 20): c'è scritto che i recettori erb/HER sono «codificati da geni erg»; la versione corretta è geni erbB (ERBB1–4). ERG è un gene diverso, un fattore di trascrizione della famiglia ETS.")

q("u1212-208", C, "h", A(20), "In un tumore il recettore HER1 è mutato in modo da essere attivo già come monomero, senza fattore di crescita. Quale ragionamento terapeutico è corretto?", [
  "Basta un anticorpo che impedisca il legame dell'EGF, perché senza ligando il recettore si spegne",
  "Conviene aumentare l'espressione di HER2, perché i suoi eterodimeri sottraggono HER1 mutato",
  "Conviene bloccare la guanilato ciclasi, perché HER1 mutato produce cGMP invece di fosforilare",
  "Serve inibire le Smad, perché il recettore monomerico segnala attraverso la via del TGF-β",
  "Bloccare il ligando serve a poco: il recettore segnala da solo, va colpito il suo segnale",
  ], 4,
  "Tra le mutazioni attivanti gli appunti citano un recettore «acceso anche in forma monomerica»: in questo caso non dipende né dal fattore di crescita né dalla dimerizzazione, quindi una strategia che blocca solo il legame del ligando è poco efficace; bisogna bloccare l'attività del recettore o la cascata a valle.")

# ── Lezione 3: GPCR e cGMP ─────────────────────────────────────────────────
C = "bm3-gpcr"

q("u1212-209", C, "f", L3, "Quali molecole possono fare da ligandi dei recettori accoppiati a proteine G?", [
  "Solo ormoni proteici e peptidici di grandi dimensioni",
  "Solo neurotrasmettitori derivati da amminoacidi aromatici",
  "Solo steroidi e altre molecole capaci di attraversare la membrana",
  "Lipidi, proteine, amminoacidi, nucleotidi e nucleosidi",
  "Solo molecole gassose diffusibili come l'NO e il CO",
  ], 3,
  "I ligandi dei GPCR sono chimicamente molto eterogenei e veicolano segnali sinaptici, autocrini, paracrini ed endocrini. Gli steroidi e l'NO hanno invece recettori intracellulari.")

q("u1212-210", C, "m", L3, "In base a che cosa si distinguono le diverse classi di subunità Gα?", [
  "In base al nucleotide che legano, GTP oppure ATP",
  "In base al numero di eliche transmembrana che possiedono",
  "In base alla proteina effettrice con cui interagiscono",
  "In base al tipo di ancora lipidica che le lega alla membrana",
  "In base alla subunità β a cui restano legate da attive",
  ], 2,
  "Le Gα vengono riconosciute per la loro funzione, cioè per l'effettore che regolano: per esempio Gs stimola e Gi inibisce l'adenilato ciclasi, mentre Gq attiva la fosfolipasi C. Le Gα non sono proteine transmembrana e, una volta attive, si separano da βγ.")

C = "bm3-cgmp"

q("u1212-211", C, "l", A(30), "Che cosa distingue le due isoforme della PKG secondo gli appunti?", [
  "La PKG-1 è un monomero; la PKG-2 è un omodimero con due siti per il cGMP per subunità",
  "La PKG-1 lega il cAMP; la PKG-2 è l'unica che risponde al cGMP prodotto dall'NO",
  "La PKG-1 è nucleare; la PKG-2 è ancorata al reticolo da una coda prenilica C-terminale",
  "PKG-1 citosolica; PKG-2 ancorata alla membrana da una miristoilazione N-terminale",
  "La PKG-1 è attivata dall'ANP; la PKG-2 è attivata solo dalla guanilato ciclasi solubile",
  ], 3,
  "Entrambe sono omodimeri con tre domini per subunità (N-terminale, regolatorio con due siti per il cGMP, catalitico); la PKG-1 è prevalentemente citosolica, la PKG-2 è ancorata alla membrana tramite miristoilazione N-terminale.")

q("u1212-212", C, "m", A(30), "Qual è il ruolo del dominio N-terminale della PKG in assenza di cGMP?", [
  "Lega il GTP e lo converte in cGMP, attivando la chinasi stessa",
  "Inibisce il dominio catalitico; il cGMP, legandosi, toglie l'inibizione",
  "Ancora la chinasi al DNA, dove fosforila i fattori di trascrizione",
  "Idrolizza il cGMP a GMP, spegnendo la chinasi dopo ogni attivazione",
  "Lega l'NO con un gruppo eme e trasmette il segnale al dominio catalitico",
  ], 1,
  "Il dominio N-terminale media l'omodimerizzazione e sopprime l'attività chinasica in assenza di cGMP. Il legame del cGMP ai due siti del dominio regolatorio cambia la conformazione e libera il nucleo catalitico. L'eme che lega l'NO sta nella guanilato ciclasi solubile.")

q("u1212-213", C, "a", L3, "Durante la vasodilatazione da NO, quali cellule producono l'NO e quali rispondono rilassandosi?", [
  "Lo producono i miociti lisci e lo ricevono le cellule endoteliali, che si rilassano",
  "Lo producono le piastrine e lo ricevono i miociti cardiaci, che si rilassano",
  "Lo producono le cellule endoteliali e lo ricevono i miociti lisci della parete",
  "Lo producono e lo ricevono le stesse cellule endoteliali, in modo autocrino",
  "Lo producono i miociti atriali e lo ricevono le cellule del tubulo renale",
  ], 2,
  "L'NO è un gas che diffonde dalle cellule endoteliali (NOS endoteliale) alle cellule muscolari lisce sottostanti; lì attiva la guanilato ciclasi solubile, il cGMP attiva la PKG e la muscolatura si rilassa. È la muscolatura liscia a contrarsi o rilassarsi, non l'endotelio.",
  note="Sbobina di Biologia molecolare, lezione 3: parla di «rilassamento muscolare dell'endotelio dei vasi» e di cGMP mantenuto alto «nell'endotelio dei vasi» dal sildenafil; la versione corretta è che l'NO prodotto dall'endotelio agisce sulle cellule muscolari lisce della parete vasale, ed è in queste che il cGMP sale e la PDE5 viene inibita (Lehninger).")

q("u1212-214", C, "a", A(50), "Nello schema degli appunti sulla via del cGMP, come viene attivata la NOS-III (eNOS) e che cosa produce?", [
  "Dal cAMP tramite PKA; trasforma la citrullina in arginina liberando NO",
  "Dal GTP tramite Gs; trasforma la glutammina in glutammato liberando NO",
  "Dall'ANP tramite il recettore GC-A; trasforma il GTP in cGMP",
  "Dalla PKG tramite fosforilazione; trasforma l'ornitina in citrullina",
  "Dal Ca²⁺-calmodulina; trasforma l'arginina in citrullina e NO",
  ], 4,
  "Nello schema l'aumento di Ca²⁺ attiva la calmodulina, che attiva la NOS-III: dall'arginina si formano citrullina e NO, che diffonde e attiva la guanilato ciclasi solubile (sGC). La reazione arginina → citrullina + NO, con NADPH e O₂, non è descritta nel testo della sbobina (Lehninger).")

# ── Lezione 4: asse ipotalamo-ipofisi ──────────────────────────────────────
C = "bm4-asse"

q("u1212-215", C, "a", L4, "Minkowski e von Mering capirono che il pancreas conteneva un fattore antidiabetico, ma non riuscirono a isolarlo. Perché?", [
  "Perché l'insulina si trova solo nel sangue e non nel tessuto pancreatico",
  "Perché le lipasi del pancreas idrolizzavano l'ormone insieme ai grassi",
  "Perché nei cani il fattore è prodotto dal fegato e non dal pancreas",
  "Perché le proteasi del pancreas distruggevano l'insulina estratta",
  "Perché l'insulina è uno steroide e precipitava nei solventi acquosi",
  ], 3,
  "Il pancreas esocrino è ricchissimo di proteasi che, durante l'estrazione, distruggevano l'insulina. Banting individuò nelle isole di Langerhans la sede del fattore e, con Best e Collip, purificò un estratto attivo sui cani diabetici.")

q("u1212-216", C, "m", L4, "Quali ormoni, tra quelli citati nella lezione, non sono controllati dall'asse ipotalamo-ipofisario?", [
  "Insulina, glucagone e somatostatina, regolati dal glucosio",
  "Gli ormoni tiroidei T3 e T4, regolati solo dalla iodemia",
  "Il cortisolo, regolato solo dal ritmo sonno-veglia",
  "Ossitocina e vasopressina, liberate dall'ipofisi anteriore",
  "LH e FSH, regolati solo dal progesterone ovarico",
  ], 0,
  "Gli ormoni delle isole di Langerhans rispondono direttamente alla concentrazione di glucosio nel sangue. T3/T4 e cortisolo dipendono da TSH e ACTH; ossitocina e vasopressina sono liberate dall'ipofisi posteriore su comando dell'ipotalamo.")

q("u1212-217", C, "h", L4, "A un soggetto sano si somministra per giorni un analogo del TRH resistente alla degradazione. Che cosa ti aspetti per il TRH prodotto dal suo ipotalamo?", [
  "Aumenta, perché il TSH stimola l'ipotalamo con un feedback positivo",
  "Non cambia, perché il TRH endogeno dipende solo dallo stimolo del SNC",
  "Aumenta, perché T3 e T4 alti stimolano la liberazione di TRH",
  "Diminuisce, per il feedback ultrabreve e per quello lungo di T3 e T4",
  "Diminuisce, perché l'analogo inibisce la sintesi di TSH nell'ipofisi",
  ], 3,
  "L'ormone di rilascio frena la propria liberazione (feedback ultrabreve); inoltre l'analogo stimola l'ipofisi a liberare TSH, aumentano T3 e T4, che con il feedback lungo inibiscono ipofisi e ipotalamo. Lo scenario applica i circuiti descritti nella lezione.")

# ── Lezione 5: insulina ────────────────────────────────────────────────────
C = "bm5-insulina"

q("u1212-218", C, "h", L5, "Perché l'insulina frena la lipolisi nell'adipocita, secondo lo schema della PKB?", [
  "La PKB fosforila e attiva la lipasi, che però consuma solo il glicerolo",
  "La PKB inibisce GLUT4, così manca il glicerolo 3-fosfato per la lipolisi",
  "La PKB attiva la GSK3, che fosforila e spegne la lipasi dei trigliceridi",
  "La PKB attiva la PKA, che defosforila la lipasi dei trigliceridi",
  "La PKB attiva la PDE3b: cala il cAMP e la lipasi resta defosforilata",
  ], 4,
  "La PKB attiva la fosfodiesterasi 3b: il cAMP diminuisce, la PKA è meno attiva e la lipasi dei trigliceridi (ormone-sensibile) resta defosforilata, cioè poco attiva. È l'azione anti-lipolitica dell'insulina, che contrasta glucagone e adrenalina.")

q("u1212-219", C, "m", L5, "In che modo la PKB attivata dall'insulina favorisce la sintesi proteica?", [
  "Attiva FRAP/mTOR e p70S6K e, bloccando la GSK3, lascia attivo eIF2B",
  "Inibisce la PP1, che altrimenti defosforilerebbe i fattori di traduzione",
  "Attiva la GSK3, che fosforila e attiva eIF2B",
  "Fosforila la glicogeno sintasi, che libera amminoacidi per i ribosomi",
  "Attiva la fosfodiesterasi, che aumenta il cAMP e la PKA nel ribosoma",
  ], 0,
  "Nello schema la PKB attiva FRAP/mTOR e la p70 S6 chinasi (che agiscono su eIF4E, eEF2 e S6) e, inibendo la GSK3, lascia eIF2B defosforilato e attivo: la traduzione aumenta.")

# ── Lezione 6: ANP ─────────────────────────────────────────────────────────
C = "bm6-anp"

q("u1212-220", C, "l", A(50), "Nello schema degli appunti sulla via del cGMP, oltre alla PKG, quali bersagli raggiunge il cGMP prodotto dai recettori dei peptidi natriuretici?", [
  "Le fosfolipasi C, che liberano IP₃ e diacilglicerolo",
  "Le adenilato ciclasi di membrana, che vengono attivate direttamente",
  "I canali del Ca²⁺ del reticolo, che si aprono e liberano calcio",
  "Le fosfodiesterasi PDE2 e PDE3, che degradano il cAMP",
  "Le subunità Gα, che scambiano GDP con GTP",
  ], 3,
  "Nello schema il cGMP agisce sulla PKG, viene idrolizzato dalla PDE5 e modula PDE2 e PDE3, che degradano il cAMP ad AMP: è un punto di incrocio tra le due vie dei nucleotidi ciclici. Il dettaglio che il cGMP attivi la PDE2 e inibisca la PDE3 non è nelle sbobine.")

q("u1212-221", C, "a", L6, "Un paziente riceve una rapida infusione di soluzione fisiologica, con aumento del volume ematico. Che cosa ti aspetti dall'asse ANP?", [
  "Più ANP: più filtrazione e natriuresi, renina e aldosterone ridotti",
  "Meno ANP: più vasopressina, meno filtrazione e più sodio riassorbito",
  "Più ANP: più renina, più angiotensina II e più aldosterone",
  "Più ANP: più cAMP nel tubulo e più acquaporine in membrana",
  "Meno ANP: più guanilato ciclasi attiva e meno sodio escreto",
  ], 0,
  "L'atrio disteso dal volume secerne ANP; il recettore guanilato ciclasi produce cGMP: aumenta la filtrazione glomerulare, cala il riassorbimento di Na⁺, si inibiscono renina e secrezione di aldosterone. L'ANP antagonizza la vasopressina.")

# ── Lezione 7: vitamina D3 e olfatto ───────────────────────────────────────
C = "bm7-vitd"

q("u1212-222", C, "m", L7, "Da quali recettori sembrano mediati gli effetti non genomici degli ormoni steroidei?", [
  "Solo dai recettori nucleari classici, che agiscono sul DNA in pochi secondi",
  "Da recettori tirosin-chinasici che legano lo steroide sul lato extracellulare",
  "Dai canali ionici ligando-dipendenti per l'acetilcolina e per il GABA",
  "Dalle proteine di trasporto plasmatiche, che fanno da recettori circolanti",
  "Da recettori nucleari posti in membrana o da recettori di membrana",
  ], 4,
  "Gli effetti rapidi (minuti) partono dalla membrana plasmatica e sembrano mediati da un sottogruppo di recettori nucleari localizzati sulla membrana o da specifici recettori di membrana; non richiedono sintesi di nuove proteine.")

q("u1212-223", C, "m", A(54), "Su quali molecole agiscono, secondo gli appunti, gli effetti rapidi non genomici di ormoni come aldosterone, estradiolo e progesterone?", [
  "Sulla trascrizione dei geni delle calbindine",
  "Sulla PKC, sul diacilglicerolo e sull'IP₃",
  "Sulla sintesi del colesterolo nel reticolo",
  "Sulla glicogeno sintasi e sulla fosforilasi",
  "Sulla 1α-idrossilasi renale della vitamina D",
  ], 1,
  "Molti steroidi (aldosterone, 17β-estradiolo, progesterone, glucocorticoidi, androgeni) stimolano in pochi minuti la protein chinasi C e vie con diacilglicerolo e IP₃. Le calbindine sono invece un effetto genomico della vitamina D3.")

C = "bm7-olfatto"

q("u1212-224", C, "m", L7, "Quale principio comune hanno le diverse vie di trasduzione olfattiva descritte nella lezione?", [
  "Un nucleotide ciclico apre canali cationici e depolarizza il neurone",
  "Il Ca²⁺ entra da canali voltaggio-dipendenti e iperpolarizza il neurone",
  "L'IP₃ libera Ca²⁺ dal reticolo e attiva la PKC sulle ciglia",
  "Una chinasi recettoriale fosforila i canali del K⁺ e li apre",
  "Il cGMP chiude i canali del Na⁺, come accade nei bastoncelli",
  ], 0,
  "Sia nella via principale (Golf → adenilato ciclasi → cAMP) sia in quella con recettori guanilato ciclasi (cGMP), il nucleotide ciclico apre canali per cationi e la cellula si depolarizza; alcune molecole attivano invece proteine G inibitorie o fosfodiesterasi.")

q("u1212-225", C, "f", A(58), "Quali altre cellule, oltre ai neuroni olfattivi, compongono l'epitelio olfattivo?", [
  "Cellule di supporto e cellule basali",
  "Coni e bastoncelli",
  "Taste receptor cells e cellule gustative",
  "Cellule cigliate dell'orecchio interno",
  "Cellule enterocromaffini",
  ], 0,
  "L'epitelio olfattivo riveste le cavità nasali: i neuroni olfattivi, con ciglia modificate e assoni, sono accompagnati da cellule di supporto e cellule basali, su una lamina basale.")

# ── Lezione 8: sintesi de novo delle purine ────────────────────────────────
C = "bm8-denovo"

q("u1212-226", C, "m", A(68), "Oltre ai nucleotidi purinici, di quali composti è precursore il PRPP?", [
  "Degli amminoacidi serina, glicina e cisteina, per transaminazione",
  "Del colesterolo, degli ormoni steroidei e degli acidi biliari",
  "Degli amminoacidi aromatici tirosina e fenilalanina",
  "Dell'eme, della biliverdina e della bilirubina",
  "Dei nucleotidi pirimidinici, dell'istidina e del triptofano",
  ], 4,
  "Il PRPP fornisce il ribosio fosfato anche ai nucleotidi pirimidinici (l'anello pirimidinico viene attaccato al PRPP dopo essere stato costruito) e alla biosintesi di istidina e triptofano.")

q("u1212-227", C, "m", A(70), "Perché la FGAM sintetasi, che trasferisce l'ammino della glutammina per l'N3, consuma ATP mentre l'amidotransferasi del primo passaggio no?", [
  "Perché qui il substrato non è attivato, come il PRPP col pirofosfato",
  "Perché la FGAM sintetasi trasferisce anche un formile preso dal THF",
  "Perché la glutammina va prima trasformata in aspartato e poi ceduta",
  "Perché l'ATP serve a chiudere subito l'anello a sei termini della base",
  "Perché l'ATP serve a invertire la configurazione del C1' del ribosio",
  ], 0,
  "Nella seconda reazione l'energia viene dal pirofosfato già legato al C1' del PRPP; nella quinta (FGAR → FGAM) non c'è un gruppo uscente attivato e l'ammino della glutammina si trasferisce a spese di ATP.")

q("u1212-228", C, "h", L8, "La lezione dice che il ribosio 5-fosfato «verrà prima fosforilato 2 volte» per formare il PRPP. Che cosa è corretto?", [
  "La PRPP sintetasi lo fosforila due volte sul C5, consumando due ATP",
  "La PRPP sintetasi aggiunge sul C1 il fosfato γ di due ATP in sequenza",
  "La PRPP sintetasi lega al C1 un pirofosfato inorganico libero nel citosol",
  "La PRPP sintetasi aggiunge un fosfato sul C1 e un altro fosfato sul C2",
  "La PRPP sintetasi trasferisce sul C1 il pirofosfato dell'ATP e libera AMP",
  ], 4,
  "La ribosio fosfato pirofosfochinasi (PRPP sintetasi) trasferisce in un'unica tappa il gruppo pirofosforico (fosfati β e γ) dell'ATP sul C1 del ribosio 5-fosfato: si formano PRPP e AMP.",
  note="Sbobina di Biologia molecolare, lezione 8: c'è scritto che il ribosio 5-fosfato «verrà prima fosforilato 2 volte»; la versione corretta è che riceve in un'unica reazione un gruppo pirofosforico dall'ATP, con liberazione di AMP (Lehninger). Anche negli appunti 2023/24, p. 68, i «due legami fosfodiesteri» dell'ATP sono in realtà legami fosfoanidridici.")

q("u1212-229", C, "l", A(71), "Quale enzima aggiunge il C2, ultimo carbonio dell'anello purinico, prima della chiusura che forma l'IMP?", [
  "GAR trasformilasi",
  "AICAR trasformilasi",
  "AIR carbossilasi",
  "SAICAR sintetasi",
  "Adenilosuccinato liasi",
  ], 1,
  "L'AICAR trasformilasi (AICAR formiltransferasi) trasferisce il formile dell'N10-formil-THF sull'AICAR e forma il FAICAR; poi l'IMP cicloidrolasi chiude l'anello. La GAR trasformilasi aggiunge invece il C8, l'AIR carbossilasi il C6.")

# ── Lezione 8: folato ──────────────────────────────────────────────────────
C = "bm8-folato"

q("u1212-231", C, "a", L8, "Quali due passaggi trasformano l'N5,N10-metilen-THF in N10-formil-THF, la forma usata per le purine?", [
  "Ossidazione a metenil-THF (NADP⁺), poi una cicloidrolasi apre l'anello",
  "Riduzione a metil-THF con NADPH, poi ossidazione diretta con O₂",
  "Isomerizzazione a N5-formil-THF con ATP, poi deaminazione dell'anello",
  "Trasferimento del metilene sul dUMP, poi ricarica del THF con il formiato",
  "Ciclodeaminazione a formimino-THF, poi ossidazione con FAD e NAD⁺",
  ], 0,
  "Il metilen-THF viene ossidato a metenil-THF (deidrogenasi NADP⁺-dipendente); la metenil-THF cicloidrolasi apre l'anello e forma l'N10-formil-THF. L'N10-formil-THF può anche formarsi direttamente dal formiato con la formil-THF sintetasi.")

q("u1212-232", C, "h", L10, "Un paziente con carenza di vitamina B12 sviluppa anemia megaloblastica pur assumendo folato con la dieta. Quale spiegazione è coerente con la lezione?", [
  "Senza B12 la DHF reduttasi è inattiva e il folato resta nella forma ossidata",
  "Senza B12 la serina idrossimetiltransferasi non riesce a caricare il THF",
  "La B12 serve ad assorbire il folato nell'intestino, che senza di essa non entra",
  "Senza B12 il metil-THF viene ossidato a formil-THF e consumato dalle purine",
  "Il folato resta bloccato come metil-THF, che senza B12 non si libera",
  ], 4,
  "La metionina sintasi trasferisce il metile del metil-THF sull'omocisteina con l'aiuto della B12. Senza B12 il folato resta intrappolato come metil-THF (la riduzione da metilene a metile è irreversibile) e manca THF per la sintesi di timidina e purine: è la «trappola dei folati».")

# ── Lezione 9: salvataggio ─────────────────────────────────────────────────
C = "bm9-salvataggio"

q("u1212-233", C, "a", A(74), "Quante molecole di 5'-metiltioadenosina si liberano formando la spermina a partire dalla putrescina, e che cosa se ne recupera?", [
  "Una; se ne recupera la guanina con l'HGPRT",
  "Due; se ne recupera l'adenina con l'APRT",
  "Due; se ne recupera l'ipoxantina con l'HGPRT",
  "Tre; se ne recupera l'adenosina con una chinasi",
  "Una; se ne recupera l'inosina con una fosforilasi",
  ], 1,
  "Ogni gruppo propilamminico ceduto dalla SAM decarbossilata (alla putrescina e poi alla spermidina) libera una 5'-metiltioadenosina: due in tutto. La metiltioadenosina fosforilasi libera adenina, che l'APRT trasforma in AMP con il PRPP.")

q("u1212-234", C, "a", L9, "Perché la via di salvataggio è energeticamente molto più conveniente della sintesi de novo, per esempio per il GMP?", [
  "Perché il salvataggio non usa il PRPP, che costa molti ATP per essere sintetizzato",
  "Perché il salvataggio produce ATP mentre lega la base recuperata al ribosio",
  "Fa GMP da guanina e PRPP in un solo passaggio, senza le tappe che consumano ATP",
  "Perché la de novo consuma solo GTP, mentre il salvataggio usa l'ATP già disponibile",
  "Perché il salvataggio avviene solo nel fegato, che ha sempre una carica energetica alta",
  ], 2,
  "Partendo dal PRPP, la sintesi de novo costruisce l'anello in molte tappe, diverse delle quali consumano ATP (più l'amminazione dell'XMP a GMP); il salvataggio fa GMP dalla guanina e dal PRPP in un solo passaggio con l'HGPRT, senza altro ATP. Anche il salvataggio usa il PRPP.")

q("u1212-235", C, "m", A(74), "Che ruolo hanno le poliammine (putrescina, spermidina, spermina) secondo gli appunti?", [
  "Aiutano gli istoni a compattare il DNA; contano nei tumori",
  "Sono coenzimi delle fosforibosiltransferasi di salvataggio",
  "Sono i donatori di ammino nella sintesi de novo delle purine",
  "Sono neurotrasmettitori inibitori derivati dal glutammato",
  "Sono prodotti di degradazione dell'acido urico eliminati con le urine",
  ], 0,
  "Le poliammine sono composti amminici che partecipano al compattamento del DNA insieme agli istoni e hanno un ruolo nella trasformazione delle cellule tumorali; la loro sintesi libera metiltioadenosina, da cui si recupera adenina.")

# ── Lezione 9: gotta ───────────────────────────────────────────────────────
C = "bm9-gotta"

q("u1212-236", C, "f", L9, "Qual è, secondo la lezione, l'intervallo accettabile dell'acido urico nel sangue e il valore ottimale?", [
  "3–7 mg/dl, meglio sotto i 5 mg/dl",
  "7–12 mg/dl, meglio sotto i 10 mg/dl",
  "0,3–1 mg/dl, meglio sotto 0,5 mg/dl",
  "70–110 mg/dl, meglio sotto i 100 mg/dl",
  "1–3 mg/dl, meglio sotto i 2 mg/dl",
  ], 0,
  "I livelli accettabili vanno da 3 a 7 mg/dl, con un ottimo sotto i 5 mg/dl; sopra 7 mg/dl si parla di iperuricemia, con rischio di precipitazione dei cristalli di urato.")

q("u1212-237", C, "h", L9, "Un bambino con sindrome di Lesch-Nyhan (HGPRT assente) riceve allopurinolo. Quale effetto del farmaco, descritto nella lezione, viene a mancare?", [
  "Il blocco della xantina ossidasi, perché l'ossipurinolo non si forma",
  "L'aumento di ipoxantina e xantina, che restano basse",
  "La riduzione dell'acido urico, perché la xantina ossidasi lavora lo stesso",
  "Il consumo di PRPP da parte del salvataggio, che frena la sintesi de novo",
  "L'inibizione dell'APRT, che nella malattia diventa il bersaglio principale",
  ], 3,
  "L'allopurinolo blocca la xantina ossidasi e abbassa l'urato; in condizioni normali l'ipoxantina accumulata viene recuperata dall'HGPRT, consumando PRPP e frenando la sintesi de novo. Senza HGPRT questo secondo effetto manca: l'urato cala, ma ipoxantina e xantina si accumulano e la sintesi de novo resta accelerata. L'applicazione al Lesch-Nyhan non è nelle sbobine (Lehninger).")

q("u1212-238", C, "a", A(77), "Un paziente gottoso produce una quantità normale di purine ma elimina poco acido urico con le urine. Quale classe di farmaci colpisce più direttamente la causa?", [
  "Gli inibitori della xantina ossidasi, come l'allopurinolo",
  "Gli antimitotici, come la colchicina",
  "Gli uricosurici, che aumentano l'escrezione urinaria",
  "Gli inibitori della PRPP sintetasi",
  "Gli antagonisti della glutammina",
  ], 2,
  "Tra le cause di iperuricemia la sbobina distingue l'eccessiva sintesi e la diminuita escrezione. Se il problema è l'escrezione, i farmaci uricosurici agiscono sulla causa; l'allopurinolo riduce la produzione, la colchicina solo l'infiammazione. L'abbinamento causa–farmaco è un ragionamento non esplicitato nelle sbobine.")

# ── Lezione 9: SCID ────────────────────────────────────────────────────────
q("u1212-239", "bm9-scid", "a", L9, "Nei linfociti di un bambino con deficit di adenosina deaminasi, come si presenta il pool dei deossinucleotidi trifosfati?", [
  "Tutti i dNTP sono alti, ma il DNA polimerasi è inibita",
  "Il dATP è basso e gli altri dNTP sono alti per compenso",
  "dGTP alto e dATP basso, perché la reduttasi riduce solo il GDP",
  "Tutti i dNTP sono normali: manca solo l'inosina",
  "dATP alto; gli altri dNTP bassi per il blocco della reduttasi",
  ], 4,
  "La deossiadenosina non deaminata viene fosforilata a dATP dalle chinasi abbondanti nei linfociti; il dATP sul sito di regolazione primaria blocca la ribonucleotide reduttasi, quindi gli altri deossinucleotidi non vengono prodotti e la replicazione si ferma.")

# ── Lezione 10: ribonucleotide reduttasi ───────────────────────────────────
C = "bm10-rnr"

q("u1212-240", C, "h", L10, "Sull'intermedio che si forma quando il 2'-OH esce come acqua, la lezione parla di «carbanione» e gli appunti di «carbocatione». Che cosa è corretto?", [
  "Carbanione: il C2' acquista una coppia di elettroni dal ditiolo",
  "Carbocatione: il C2' riceve poi un idruro dalla seconda cisteina",
  "Carbanione: il C3' perde un protone e stabilizza il radicale",
  "Né l'uno né l'altro: l'acqua esce dopo che il C2' è stato ridotto",
  "Carbocatione: il C3' riceve un idruro dalla tioredossina",
  ], 1,
  "Il radicale strappa un H al C3'; una cisteina protona il 2'-OH, che esce come acqua lasciando un catione (stabilizzato dal radicale vicino); l'altra cisteina cede un idruro al C2'. Per accettare un idruro serve una carica positiva, non negativa.",
  note="Sbobina di Biologia molecolare, lezione 10: l'intermedio è chiamato «carbanione»; la versione corretta è un catione (carbocatione radicalico) sul ribosio, come riportano gli appunti 2023/24, p. 85, e il Lehninger.")

q("u1212-241", C, "m", A(85), "Su quale atomo del ribosio agisce per primo il residuo radicalico, e dove avviene la riduzione?", [
  "Sul C1', da cui stacca la base; la riduzione avviene sul C2'",
  "Sul C3', da cui toglie un idrogeno; la riduzione avviene sul C2'",
  "Sul C2', da cui toglie l'ossidrile; la riduzione avviene sul C3'",
  "Sul C5', da cui toglie il fosfato; la riduzione avviene sul C3'",
  "Sul C4', da cui apre l'anello; la riduzione avviene sul C1'",
  ], 1,
  "Il radicale attacca la posizione 3' trasferendo la natura radicalica sul ribosio; poi il 2'-OH esce come acqua e il C2' viene ridotto, formando il deossiribosio.")

q("u1212-242", C, "a", A(86), "Serve più dADP per la replicazione. Quale deossinucleotide, legandosi alla subunità R1, orienta la reduttasi verso l'ADP?", [
  "Il dATP",
  "Il dTTP",
  "Il dGTP",
  "L'ATP",
  "Il dCTP",
  ], 2,
  "Sul sito di specificità il dATP favorisce la riduzione di CDP e UDP, il dTTP quella del GDP, il dGTP quella dell'ADP: così i quattro deossinucleotidi restano bilanciati. L'ATP agisce sul sito di regolazione primaria.",
  note="Appunti 2023/24, p. 86: c'è scritto che il deossiGTP «stimola la riduzione di ATP»; la versione corretta è che stimola la riduzione dell'ADP a dADP, come riporta la lezione 10 (l'enzima agisce sui difosfati).")

q("u1212-243", C, "a", L10, "Nella ribonucleotide reduttasi di classe I, dove si trovano il radicale tirosilico stabile e il residuo X che attacca il substrato?", [
  "Entrambi nella subunità R2, vicini al centro diferrico",
  "Il radicale tirosilico in R1; il residuo X in R2",
  "Entrambi nella subunità R1, nel sito di specificità",
  "Tirosina radicalica in R2; residuo X, una cisteina, in R1",
  "Il radicale tirosilico nella tioredossina; il residuo X in R2",
  ], 3,
  "La tirosina 122 con il centro diferrico sta in R2, lontano dal sito attivo; trasferisce la natura radicalica a una cisteina di R1 (Cys439 in E. coli), che forma il radicale tiilico e attacca il substrato. Anche le due cisteine che riducono il ribosio sono in R1.",
  note="Sbobina di Biologia molecolare, lezione 10 (e appunti 2023/24, p. 85): il residuo X che forma il radicale nel sito catalitico è attribuito alla subunità R2; nella versione corretta il residuo X è una cisteina della subunità R1, mentre R2 contiene la tirosina radicalica e il centro diferrico (Stryer).")

q("u1212-244", C, "f", A(85), "Da quale molecola provengono, in ultima analisi, gli elettroni che riportano allo stato ridotto la ribonucleotide reduttasi?", [
  "Dal NADPH, via tioredossina o glutaredossina",
  "Dal NADH, tramite il complesso I mitocondriale",
  "Dal FADH₂, tramite la succinato deidrogenasi",
  "Dall'ascorbato, tramite il centro diferrico",
  "Dal coenzima Q ridotto, tramite il citocromo c",
  ], 0,
  "La tioredossina riduce l'enzima ed è a sua volta ridotta dalla tioredossina reduttasi (FAD) con il NADPH; in alternativa agisce la glutaredossina, rigenerata dal glutatione, che la glutatione reduttasi riduce con il NADPH.")

# ── Lezione 10: antimetaboliti ─────────────────────────────────────────────
C = "bm10-farmaci"

q("u1212-245", C, "f", L10, "Che cosa distingue 6-mercaptopurina e 6-tioguanina dalle purine naturali, e in quali tumori si usano?", [
  "Hanno un fluoro al posto di un idrogeno; tumori solidi",
  "Hanno un azoto al posto di un carbonio; tumori solidi",
  "Hanno uno zolfo al posto di un ossigeno; tumori liquidi",
  "Hanno un arabinosio al posto del ribosio; tumori liquidi",
  "Hanno un gruppo azido al posto del 3'-OH; tumori solidi",
  ], 2,
  "6-mercaptopurina e 6-tioguanina portano uno zolfo al posto dell'ossigeno in posizione 6 e si usano nei tumori liquidi; il 5-fluorouracile (fluoro) nei tumori solidi.")

q("u1212-246", C, "f", A(86), "In che cosa trasforma la 6-mercaptopurina la xantina ossidasi, prima dell'eliminazione?", [
  "In tioinosina monofosfato",
  "In ossipurinolo",
  "In acido tiourico",
  "In acido urico e solfato",
  "In 6-tioguanina",
  ], 2,
  "La xantina ossidasi degrada la 6-mercaptopurina ad acido tiourico, che viene eliminato; per questo si associa l'allopurinolo. La tioinosina monofosfato è invece il prodotto attivo formato dall'HGPRT.")

q("u1212-247", C, "h", L10, "Un paziente trapiantato in terapia con azatioprina inizia a prendere allopurinolo per la gotta. Quale conseguenza è la più prevedibile?", [
  "L'azatioprina diventa inefficace, perché l'allopurinolo ne blocca la conversione",
  "Si accumula più 6-mercaptopurina: l'effetto e la tossicità aumentano",
  "Nessuna: i due farmaci agiscono su vie metaboliche che non si incrociano",
  "L'urato sale, perché la 6-mercaptopurina diventa substrato della xantina ossidasi",
  "L'immunosoppressione si spegne, perché l'HGPRT viene inibita",
  ], 1,
  "L'azatioprina viene convertita (per riduzione non enzimatica) in 6-mercaptopurina, che la xantina ossidasi degrada ad acido tiourico. L'allopurinolo blocca questa degradazione: la sbobina lo usa per potenziare il farmaco; senza ridurre la dose, l'effetto mielotossico aumenta (la riduzione della dose non è nelle sbobine).")

# ── Lezione 11: epcidina ───────────────────────────────────────────────────
C = "bm11-epcidina"

q("u1212-248", C, "a", A(103), "Tra le condizioni che, secondo gli appunti, inibiscono la sintesi di epcidina c'è l'abuso di alcol. Che conseguenza ci si aspetta su ferro e ferroportina?", [
  "Ferroportina degradata, ferro trattenuto negli enterociti e anemia",
  "Ferroportina degradata, transferrina satura e depositi epatici ridotti",
  "Ferroportina attiva, ma il ferro resta nella ferritina dei macrofagi",
  "Nessun effetto, perché l'epcidina agisce solo sui precursori eritroidi",
  "Ferroportina attiva, più assorbimento e rischio di sovraccarico",
  ], 4,
  "Con poca epcidina la ferroportina non viene internalizzata: enterociti e macrofagi continuano a rilasciare ferro e l'assorbimento resta alto. Tra le cause di sovraccarico gli appunti citano infatti l'eccessiva ingestione di etanolo.")

q("u1212-249", C, "h", L11, "Un paziente ha un'eritropoiesi inefficace (molti precursori eritroidi che muoiono nel midollo) e non è mai stato trasfuso. Eppure sviluppa sovraccarico di ferro. Perché?", [
  "I precursori morti liberano ferritina, che aumenta l'epcidina e l'assorbimento",
  "L'eritropoiesi inefficace aumenta l'epcidina, che stimola la ferroportina",
  "I precursori eritroidi rilasciano ferro con la loro ferroportina, che non risponde",
  "L'eritropoiesi, anche inefficace, inibisce l'epcidina: più ferro assorbito",
  "L'epcidina alta blocca la transferrina, che lascia il ferro nei tessuti",
  ], 3,
  "L'epcidina è inibita dall'attività eritropoietica, anche inefficace: il fegato ne produce poca, la ferroportina resta in membrana e l'intestino continua ad assorbire ferro anche se i depositi sono pieni. I precursori eritroidi non hanno sistemi di rilascio del ferro.")

q("u1212-250", C, "f", A(104), "In quali organi si accumula il ferro nell'emocromatosi, secondo gli appunti?", [
  "Nel rene, nel polmone e nella milza",
  "Nella cute, nel muscolo e nell'osso",
  "Nel cervello, nell'occhio e nell'orecchio",
  "Nel fegato, nel pancreas e nel cuore",
  "Nell'intestino, nello stomaco e nell'esofago",
  ], 3,
  "Nell'emocromatosi (per esempio per produzione insufficiente di epcidina) il ferro si accumula soprattutto in fegato, pancreas e cuore; la terapia è il salasso o i chelanti.")

"""Giro 2026-12-03, blocco 1 – Biochimica I, argomenti meno coperti: metabolismo e acqua (pp. 7–10),
classificazione e nutrizione degli amminoacidi (pp. 16–21, 33–34), differenze Hb/Mb (pp. 69–75),
cinetica, inibizione, regolazione e marcatori enzimatici (pp. 120–154), legame glicosidico e
glicoproteine (pp. 187–194), steroidi (pp. 207–208), digestione e lipoproteine (pp. 219–222)."""
from bank_common import q as _q

S = "Biochimica I"


def q(*a, **k):
    k.setdefault("src", S)
    _q(*a, **k)


# ── Metabolismo (pp. 7–10) ───────────────────────────────────────────────
C = "d1-metabolismo"

q("u1203-005", C, "h", "7", "Il citosol contiene circa un migliaio di piccole molecole organiche (amminoacidi, nucleotidi, zuccheri fosforilati, acidi carbossilici). Perché non escono liberamente dalla cellula?", [
  "Sono legate covalentemente al citoscheletro, che le trattiene nel citosol",
  "Sono troppo grandi per i pori della membrana, aperti solo ad acqua e gas",
  "Sono apolari e restano sciolte tra le code idrofobiche del doppio strato",
  "Si legano agli ioni del citosol e formano aggregati insolubili nel citoplasma",
  "Sono polari o cariche, e il doppio strato lipidico non le lascia passare",
  ], 4,
  "La sbobina sottolinea che queste molecole sono polari o cariche e quindi solubili in acqua: per questo la membrana plasmatica, con il suo interno idrofobico, è impermeabile a esse e servono trasportatori.")

# ── Acqua (pp. 8–10) ─────────────────────────────────────────────────────
C = "d1-acqua"

q("u1203-006", C, "f", "9", "Quale solvente è adatto a sciogliere composti idrofobici come lipidi e cere?", [
  "Acqua pura",
  "Salamoia",
  "Acqua di mare",
  "Cloroformio",
  "Acqua zuccherata",
  ], 3,
  "I solventi apolari come cloroformio e benzene sciolgono le molecole idrofobiche; acqua e soluzioni acquose sciolgono sali e molecole polari o cariche.")

q("u1203-008", C, "m", "9", "Quale di questi gruppi NON favorisce la solubilità in acqua di una biomolecola?", [
  "Un gruppo carbossilico ionizzato",
  "Un gruppo amminico protonato",
  "Una lunga catena idrocarburica",
  "Un gruppo estere fosforico",
  "Un gruppo anidride fosforica",
  ], 2,
  "Secondo la sbobina l'acqua scioglie le biomolecole con gruppi carichi: carbossili ionizzati, ammine protonate, esteri e anidridi fosforiche. Una catena idrocarburica è apolare e non forma legami a idrogeno.")

q("u1203-009", C, "a", "8", "La sbobina dice che ogni molecola d'acqua forma legami a idrogeno con altre quattro «nel ghiaccio». Perché questa precisazione?", [
  "Nel liquido l'ossigeno perde la geometria tetraedrica e non forma più legami",
  "Nel liquido ogni molecola fa più di quattro legami, perché è più vicina alle altre",
  "Nel liquido le molecole si muovono e i legami si rompono e riformano di continuo",
  "Nel liquido i legami a idrogeno diventano covalenti e non si contano più come tali",
  "Nel liquido l'acqua è quasi tutta ionizzata e i legami uniscono solo H₃O⁺ e OH⁻",
  ], 2,
  "La geometria quasi tetraedrica permette quattro legami a idrogeno, realizzati in modo stabile nel reticolo del ghiaccio; nel liquido le molecole sono disordinate e in movimento, i legami si formano e si rompono continuamente e in media sono meno di quattro (circa 3,4 secondo Lehninger, non è nelle sbobine).")

# ── Classificazione degli amminoacidi (p. 16, 33–34) ─────────────────────
C = "d2-classificazione"

q("u1203-010", C, "f", "16", "Quali amminoacidi conferiscono alle proteine la capacità di assorbire la luce a 280 nm?", [
  "I solforati: Cys e Met",
  "I basici: Lys, Arg e His",
  "Gli acidi: Asp e Glu",
  "Gli alifatici: Val, Leu e Ile",
  "Gli aromatici: Phe, Tyr e Trp",
  ], 4,
  "Gli anelli aromatici assorbono nell'ultravioletto e danno alle proteine l'assorbimento a 280 nm, sfruttato con lo spettrofotometro per rilevarle e dosarle.")

q("u1203-012", C, "a", "16, 33–34", "Due proteine pure, alla stessa concentrazione molare, danno assorbanze a 280 nm molto diverse. Qual è la spiegazione più probabile?", [
  "Hanno un diverso punto isoelettrico, che sposta il loro massimo di assorbimento",
  "Hanno un diverso contenuto di triptofano e tirosina, quindi un diverso ε",
  "Hanno un diverso numero di legami peptidici, che assorbono proprio a 280 nm",
  "Hanno un diverso peso molecolare, e l'assorbanza dipende solo dalla massa",
  "Hanno un diverso contenuto di α-eliche, che assorbono più dei foglietti β",
  ], 1,
  "Per la legge di Lambert-Beer A = ε·c·l: a parità di concentrazione e cammino ottico conta ε, che per una proteina deriva dagli amminoacidi aromatici che contiene (soprattutto il triptofano, poi la tirosina). I legami peptidici assorbono molto più in basso, intorno a 200–220 nm (non è nelle sbobine).")

# ── Classificazione nutrizionale (pp. 20–21) ─────────────────────────────
C = "d2-nutrizionale"

q("u1203-014", C, "f", "20", "Quale di questi amminoacidi è essenziale?", [
  "Treonina",
  "Alanina",
  "Serina",
  "Asparagina",
  "Glutammato",
  ], 0,
  "Nella tabella della sbobina gli essenziali sono isoleucina, leucina, valina, istidina, lisina, metionina, fenilalanina, triptofano e treonina; alanina, serina, asparagina e glutammato sono non essenziali.")

q("u1203-015", C, "m", "20", "La tirosina è semiessenziale. Da quale amminoacido si ricava?", [
  "Triptofano",
  "Isoleucina",
  "Fenilalanina",
  "Metionina",
  "Glutammina",
  ], 2,
  "I semiessenziali si ricavano da altri amminoacidi se questi arrivano a sufficienza con la dieta: la tirosina dalla fenilalanina, la cisteina dalla metionina.")

q("u1203-016", C, "m", "20", "Quale gruppo comprende solo amminoacidi condizionalmente essenziali, secondo la tabella della sbobina?", [
  "Leucina, lisina, valina e treonina",
  "Alanina, serina, aspartato e glutammato",
  "Cisteina, tirosina, metionina e fenilalanina",
  "Istidina, triptofano, asparagina e serina",
  "Arginina, glicina, glutammina e prolina",
  ], 4,
  "La tabella elenca come condizionalmente essenziali arginina, glicina, glutammina e prolina: l'organismo li sintetizza, ma in fasi come la crescita servono anche con la dieta. Leucina, lisina, valina e treonina sono essenziali.")

q("u1203-017", C, "l", "20", "La transaminasi che forma alanina dal piruvato (alanina transaminasi, ALT) è nota anche con quale sigla?", [
  "GOT, glutammato-ossalacetato transaminasi",
  "GPT, glutammato-piruvato transaminasi",
  "GTP, guanosina trifosfato transaminasi",
  "LDH, lattato deidrogenasi piruvica",
  "PDH, piruvato deidrogenasi transaminasi",
  ], 1,
  "L'ALT trasferisce il gruppo amminico dal glutammato al piruvato (che diventa alanina) formando α-chetoglutarato: per questo si chiama anche GPT. La GOT è l'aspartato transaminasi (AST).",
  note="Sbobina di Biochimica I, p. 20: c'è scritto «catalizzata dalla GTP o alanina transaminasi»; la sigla corretta è GPT (glutammato-piruvato transaminasi), il GTP è un nucleotide (Lehninger).")

# ── Differenze tra emoglobina e mioglobina (pp. 69–75) ───────────────────
C = "d4-hbmb"

q("u1203-020", C, "m", "73", "Mioglobina e catene dell'emoglobina hanno un ripiegamento quasi identico. Secondo la sbobina, quale tratto cambia?", [
  "L'elica F, che nella mioglobina non coordina il ferro",
  "L'elica E, assente nelle catene dell'emoglobina",
  "L'elica A, che nella mioglobina è un foglietto β",
  "L'elica D, molto più pronunciata nella mioglobina",
  "L'elica H, che nell'emoglobina forma la tasca dell'eme",
  ], 3,
  "La sbobina indica come unica differenza del ripiegamento globale l'elica D, molto più pronunciata nella mioglobina (nelle catene α dell'emoglobina manca del tutto, Stryer). Le eliche E ed F, con le istidine distale e prossimale, sono conservate in entrambe.")

q("u1203-021", C, "h", "73–75", "Perché la mioglobina non mostra cooperatività, pur avendo un eme e una tasca simili a quelli di una subunità di emoglobina?", [
  "Il suo ferro è allo stato ferrico e lega l'O₂ in modo irreversibile",
  "Non ha l'istidina prossimale, quindi il ferro non si muove con l'O₂",
  "È una sola catena: non ha altre subunità a cui trasmettere il cambio",
  "Ha affinità troppo bassa per legare più di un O₂ alla volta sull'eme",
  "Lega quattro O₂ contemporaneamente, quindi la curva resta iperbolica",
  ], 2,
  "La cooperatività nasce dai contatti tra subunità: il cambio conformazionale di una subunità che lega l'O₂ si trasmette alle altre. La mioglobina ha solo struttura terziaria, un eme e un solo O₂: coefficiente di Hill 1 e curva iperbolica.")

q("u1203-022", C, "l", "72", "Quali residui, oltre all'istidina distale, creano l'ambiente idrofobico della tasca dell'eme nella mioglobina?", [
  "Aspartato E11 e lisina CD1",
  "Serina E11 e glutammato CD1",
  "Arginina E11 e istidina CD1",
  "Glutammina E11 e tirosina CD1",
  "Valina E11 e fenilalanina CD1",
  ], 4,
  "Le catene laterali apolari di Val E11 e Phe CD1 sporgono nella tasca, tengono fuori l'acqua e mantengono il ferro ferroso in grado di legare l'O₂ in modo reversibile.",
  note="Sbobina di Biochimica I, p. 72: c'è scritto che l'ambiente idrofobico «deriva dall'alanina 11 e dalla fenilalanina CD1»; il residuo in posizione E11 è una valina (Val E11, Stryer).")

# ── Cinetica enzimatica (pp. 118–126) ────────────────────────────────────
C = "d6-cinetica"

q("u1203-025", C, "m", "121", "Nello schema E + S ⇄ ES → E + P, quale costante di velocità è di secondo ordine?", [
  "k₂, perché trasforma ES in due prodotti",
  "k₋₁, perché libera insieme E e S",
  "kcat, perché dipende dalla [E] totale",
  "k₁, perché dipende sia da [E] sia da [S]",
  "Nessuna: sono tutte costanti di primo ordine",
  ], 3,
  "k₁ descrive la formazione di ES e dipende dalle concentrazioni di enzima e substrato (secondo ordine); k₋₁ e k₂ dipendono solo da [ES] (primo ordine).",
  note="Sbobina di Biochimica I, p. 121: chiama k₁ «costante di formazione di prodotto» e k₂ «costante di decomposizione»; k₁ è la costante di formazione del complesso ES, k₂ quella della sua trasformazione in E + P (Lehninger).")

q("u1203-026", C, "a", "122", "Che cosa succede quando la [S] è molto più alta della Km?", [
  "Quasi tutto l'enzima è ES e v ≈ Vmax, indipendente da [S]",
  "Quasi tutto l'enzima è libero e v cresce in modo lineare con [S]",
  "Metà dell'enzima è legato come ES e v resta a metà della Vmax",
  "La Km si abbassa e l'enzima diventa più affine per il substrato",
  "Prevale la reazione inversa e v diminuisce al crescere di [S]",
  ], 0,
  "A saturazione l'enzima totale coincide con il complesso ES: la velocità dipende solo da [E]T e aggiungere substrato non la aumenta più. La Km è una costante e non cambia con [S].")

q("u1203-027", C, "m", "123", "Un enzima ha Km = 0,1 mM per il substrato S e Km = 5 mM per il substrato S'. Che cosa concludi?", [
  "Ha più affinità per S, e arriva a metà Vmax a [S] più bassa",
  "Ha più affinità per S', perché la sua Km è più grande",
  "Trasforma S' più in fretta, perché la Km alta indica Vmax alta",
  "Non può legare S', perché una Km così alta esclude il legame",
  "Ha la stessa affinità, perché la Km non dipende dal substrato",
  ], 0,
  "Più bassa è la Km, più alta è l'affinità: con S l'enzima raggiunge metà della Vmax già a 0,1 mM. S' viene comunque trasformato, ma servono concentrazioni molto più alte.")

q("u1203-028", C, "h", "124", "Dopo un pasto la glicemia nella vena porta passa da circa 5 a 10 mM. Che cosa succede alla fosforilazione del glucosio nel fegato?", [
  "Resta uguale: l'esochinasi epatica è già satura e lavora alla sua Vmax",
  "Diminuisce: il glucosio in eccesso inibisce la glucochinasi a Km alta",
  "Aumenta: l'esochinasi ha Km alta e accelera solo a glicemia elevata",
  "Aumenta: la glucochinasi ha Km alta e non è satura, l'esochinasi sì",
  "Resta uguale: la glucochinasi ha Km bassa ed è già satura a digiuno",
  ], 3,
  "L'esochinasi, presente in tutte le cellule, ha Km bassa ed è satura già alla glicemia di digiuno. La glucochinasi epatica ha Km alta: a 10 mM lavora più in fretta che a 5 mM, così il fegato capta il glucosio in eccesso.")

q("u1203-029", C, "l", "125", "Nel grafico dei doppi reciproci (Lineweaver-Burk), quanto vale la pendenza della retta?", [
  "Km/Vmax",
  "Vmax/Km",
  "1/Vmax",
  "−1/Km",
  "Km·Vmax",
  ], 0,
  "Facendo il reciproco dell'equazione di Michaelis-Menten si ottiene 1/v₀ = (Km/Vmax)·(1/[S]) + 1/Vmax: la pendenza è Km/Vmax, l'intercetta sull'asse y 1/Vmax e quella sull'asse x −1/Km.")

q("u1203-030", C, "m", "122–123", "Che cosa distingue la curva v/[S] di un enzima allosterico da quella di Michaelis-Menten?", [
  "È iperbolica, ma la Km cambia con la quantità di enzima presente",
  "È lineare, perché un enzima allosterico non si satura mai di substrato",
  "È iperbolica, ma la Vmax non dipende più dalla quantità di enzima",
  "È sigmoidale perché l'enzima ha un unico sito per il suo substrato",
  "È sigmoidale e dipende anche da ligandi che si legano ad altri siti",
  ], 4,
  "Gli enzimi allosterici non seguono la cinetica di Michaelis-Menten: hanno curve sigmoidali e la loro attività è accelerata o rallentata da molecole che si legano ai siti allosterici, diversi dal sito attivo.")

# ── Inibizione (pp. 144–148) ─────────────────────────────────────────────
C = "d6-inibizione"

q("u1203-033", C, "a", "144–145", "Un inibitore competitivo, alla concentrazione usata, raddoppia la Km apparente (α = 2). A [S] = Km, quale frazione della Vmax ottieni?", [
  "Metà",
  "Un quarto",
  "Due terzi",
  "Un terzo",
  "Un sesto",
  ], 3,
  "v = Vmax·[S]/(α·Km + [S]) = Vmax·Km/(2Km + Km) = Vmax/3. Senza inibitore, a [S] = Km, la velocità sarebbe Vmax/2.")

q("u1203-034", C, "a", "147", "Nell'inibizione mista, a quali equilibri si riferiscono le due costanti di inibizione Kᵢ e K'ᵢ?", [
  "Kᵢ a E + S ⇄ ES, K'ᵢ a ES + I ⇄ ESI",
  "Kᵢ a E + I ⇄ EI, K'ᵢ a E + S ⇄ ES",
  "Kᵢ a ES ⇄ E + P, K'ᵢ a EI ⇄ E + I",
  "Kᵢ a ESI ⇄ EI + S, K'ᵢ a E + S ⇄ ES",
  "Kᵢ a E + I ⇄ EI, K'ᵢ a ES + I ⇄ ESI",
  ], 4,
  "L'inibitore misto lega sia l'enzima libero (equilibrio E + I ⇄ EI, costante Kᵢ, termine α) sia il complesso ES (ES + I ⇄ ESI, costante K'ᵢ, termine α'). Nel caso non competitivo puro α = α'.",
  note="Sbobina di Biochimica I, p. 147: definisce Kᵢ come «costante dell'equilibrio tra enzima libero e complesso ES» e dice che nell'inibizione mista α e α' «sono identici»; Kᵢ riguarda l'equilibrio tra E ed EI, e α = α' vale solo per la non competitiva pura, caso particolare della mista (Lehninger).")

q("u1203-035", C, "h", "147", "Nel grafico dei doppi reciproci, dove si incrociano le rette con e senza un inibitore non competitivo puro?", [
  "Sull'asse y, in 1/Vmax, perché la Vmax non cambia",
  "Sull'asse x, in −1/Km, perché la Km non cambia",
  "Mai: sono parallele, perché la pendenza è la stessa",
  "Sopra l'asse x a sinistra, perché cambiano Km e Vmax",
  "Nell'origine, perché passano entrambe per lo zero",
  ], 1,
  "Il non competitivo puro abbassa la Vmax (intercetta 1/Vmax più alta) senza modificare la Km: le rette hanno la stessa intercetta −1/Km sull'asse x. Il punto d'incrocio non è scritto nel testo della sbobina (Lehninger); le rette parallele sono dell'incompetitivo, l'incrocio sull'asse y del competitivo.")

q("u1203-036", C, "h", "23, 144", "Per capire se un inibitore è reversibile o irreversibile sottoponi l'enzima inibito a dialisi. Che cosa ti aspetti?", [
  "Se è irreversibile l'attività torna; se è reversibile l'enzima resta inattivo",
  "In entrambi i casi l'attività torna, perché la dialisi rompe ogni legame",
  "Se è reversibile l'attività torna; se è covalente l'enzima resta inattivo",
  "In entrambi i casi l'enzima resta inattivo, perché la dialisi lo denatura",
  "Torna solo con gli incompetitivi, perché si staccano insieme al substrato",
  ], 2,
  "La dialisi allontana le piccole molecole sfruttando le dimensioni maggiori delle proteine: un inibitore legato con legami non covalenti si dissocia e viene rimosso, uno legato covalentemente resta sull'enzima. L'uso della dialisi per distinguerli non è nelle sbobine (Lehninger).")

# ── Regolazione (pp. 148–154) ────────────────────────────────────────────
C = "d6-regolazione"

q("u1203-037", C, "m", "149", "Nell'aspartato transcarbamilasi, quale molecola agisce da modulatore allosterico omotropico?", [
  "Il CTP, prodotto finale della via",
  "L'ATP, purina che segnala energia",
  "L'aspartato, substrato dell'enzima",
  "L'UTP, pirimidina simile al CTP",
  "Il GTP, legato alle catene regolatrici",
  ], 2,
  "Il modulatore è omotropico quando è il substrato stesso: il legame dell'aspartato rende la curva sigmoidale (cooperatività). CTP e ATP si legano alle subunità regolatrici e sono modulatori eterotropici, il primo negativo (curva verso destra), il secondo positivo.")

q("u1203-039", C, "a", "151", "Perché nel cuore prevale l'isoenzima H₄ della lattato deidrogenasi?", [
  "Lavora meglio in anaerobiosi e trasforma in fretta il piruvato in lattato",
  "Ha bassa affinità per i substrati, così non si satura durante lo sforzo",
  "Lavora meglio in aerobiosi: il piruvato lo inibisce e va ossidato",
  "Non è inibito dal piruvato, quindi produce lattato anche a riposo",
  "Usa il FAD al posto del NAD⁺, che nel cuore è più abbondante",
  ], 2,
  "Secondo la sbobina H₄ ha maggiore affinità per i substrati, è inibito dal piruvato e lavora meglio in ambiente aerobio: nel cuore, tessuto aerobio, il piruvato non diventa lattato ma viene ossidato nel mitocondrio. M₄ lavora meglio in anaerobiosi.")

q("u1203-040", C, "f", "152", "Quali cellule producono l'enteropeptidasi (enterochinasi)?", [
  "Le cellule acinose del pancreas",
  "Gli enterociti dell'intestino",
  "Le cellule principali dello stomaco",
  "Gli epatociti dei lobuli epatici",
  "Le cellule β delle isole pancreatiche",
  ], 1,
  "Gli zimogeni sono prodotti dalle cellule acinose del pancreas esocrino; nel lume intestinale l'enteropeptidasi prodotta dagli enterociti converte il tripsinogeno in tripsina.")

q("u1203-041", C, "h", "152–153", "Un neonato ha un deficit congenito di enteropeptidasi. Quali proteasi pancreatiche restano in gran parte inattive nel lume intestinale?", [
  "Solo la tripsina; gli altri zimogeni si attivano da soli",
  "Solo chimotripsina ed elastasi, attivate dall'enterochinasi",
  "Tripsina, chimotripsina, elastasi e carbossipeptidasi",
  "Nessuna, perché la pepsina attiva tutti gli zimogeni",
  "Solo la carbossipeptidasi, che dipende dall'enterochinasi",
  ], 2,
  "L'enteropeptidasi attiva il tripsinogeno; la tripsina poi si autoattiva e attiva chimotripsinogeno, procarbossipeptidasi e proelastasi. Senza il primo passaggio l'intera cascata resta quasi ferma e le proteine della dieta non vengono digerite.")

q("u1203-042", C, "m", "153", "Perché è proprio la tripsina a tagliare il chimotripsinogeno tra Arg15 e Ile16?", [
  "Taglia dopo residui aromatici, come l'isoleucina in posizione 16",
  "Taglia dopo residui piccoli, come la serina in posizione 14",
  "Taglia dopo residui acidi, come i quattro aspartati iniziali",
  "Taglia dopo residui idrofobici, come la leucina in posizione 13",
  "Taglia dopo residui basici, come l'arginina in posizione 15",
  ], 4,
  "La tasca di specificità della tripsina è profonda e accoglie le catene laterali basiche di lisina e arginina: il legame tagliato è quello che segue il residuo basico. I residui aromatici sono riconosciuti dalla chimotripsina.",
  note="Sbobina di Biochimica I, p. 153 (e p. 132): c'è scritto che la tripsina «riconosce legami peptidici contenenti aa aromatici» (o con catene idrofobiche); la tripsina taglia dopo Lys e Arg, è la chimotripsina a preferire gli aromatici, come la stessa sbobina dice a p. 135 (Lehninger).")

# ── Localizzazione e marcatori (pp. 128–130) ─────────────────────────────
C = "d6-marcatori"

q("u1203-046", C, "a", "128", "Perché è utile che la sintesi degli acidi grassi (citosol) e la loro ossidazione (mitocondrio) stiano in compartimenti diversi?", [
  "La sintesi richiede ossigeno, che si trova solo dentro il mitocondrio",
  "Due vie opposte separate non si annullano e si regolano a parte",
  "L'ossidazione richiede NADPH, che si produce soltanto nel citosol",
  "Gli acidi grassi non possono mai attraversare la membrana mitocondriale",
  "La sintesi ha bisogno degli enzimi idrolitici che stanno nei lisosomi",
  ], 1,
  "La sbobina sottolinea che la compartimentazione è fondamentale nel controllo metabolico; tenendo separate due vie opposte si evita un ciclo inutile che consumerebbe energia e ognuna può essere regolata per conto suo (il motivo non è nelle sbobine, Lehninger).")

q("u1203-047", C, "h", "129–130", "Dopo una maratona un atleta ha la creatina chinasi totale molto alta, ma la frazione CK-MB è normale. Come interpreti il dato?", [
  "L'aumento viene dal cuore, che contiene soprattutto CK-MM",
  "È in corso un infarto, perché la CK-MB sale dopo la CK totale",
  "L'aumento viene dal cervello, che contiene soprattutto CK-MB",
  "Il dato è impossibile: la CK totale sale solo con la CK-MB",
  "L'aumento viene dal muscolo scheletrico, ricco di CK-MM",
  ], 4,
  "Le isoforme della CK sono distribuite in modo diverso nei tessuti e indicano l'organo danneggiato: la CK-MB è tipica del miocardio, la CK-MM (CK3) del muscolo scheletrico, la CK-BB (CK1) del cervello. Il dettaglio delle isoforme per tessuto non è nelle sbobine (Lehninger).",
  note="Sbobina di Biochimica I, pp. 129–130: l'enzima è chiamato «cheratinachinasi»; il nome corretto è creatina chinasi (CK), che non ha nulla a che fare con la cheratina.")

# ── Legame glicosidico (pp. 187–190) ─────────────────────────────────────
C = "d9-glicosidico"

q("u1203-049", C, "a", "188", "Nel lattosio, quale residuo conserva il carbonio anomerico libero che rende lo zucchero riducente?", [
  "Il galattosio, con il C1 non impegnato nel legame",
  "Il glucosio, con il C1 non impegnato nel legame",
  "Il glucosio, con il C4 non impegnato nel legame",
  "Il galattosio, con il C4 non impegnato nel legame",
  "Nessuno, perché entrambi i C1 sono impegnati",
  ], 1,
  "Nel lattosio il C1 del galattosio (anomero β) è impegnato nel legame β(1→4) con il C4 del glucosio, che è all'estremità non riducente; il C1 del glucosio resta libero e ossidabile, quindi il lattosio è riducente.")

q("u1203-050", C, "a", "189–190", "Perché le numerose ramificazioni del glicogeno ne permettono una mobilizzazione rapida?", [
  "Creano molte estremità riducenti, su cui la fosforilasi lavora insieme",
  "I legami α(1→6) si idrolizzano più in fretta dei legami α(1→4)",
  "Rendono il glicogeno solubile nel sangue, da cui esce dal fegato",
  "Creano tante estremità non riducenti, su cui gli enzimi agiscono",
  "Riducono le estremità, così gli enzimi trovano subito l'unica libera",
  ], 3,
  "Ogni ramificazione aggiunge un'estremità non riducente; gli enzimi che degradano o allungano il glicogeno agiscono proprio su queste estremità, quindi tante estremità significano molti punti di attacco contemporanei. L'estremità riducente è una sola e non è usata dagli enzimi.")

# ── Glicoproteine (pp. 192–194) ──────────────────────────────────────────
C = "d9-glicoproteine"

q("u1203-052", C, "m", "193", "Nella marcatura delle idrolasi lisosomiali, che cosa fa la fosfodiesterasi della seconda tappa?", [
  "Stacca la N-acetilglucosammina e lascia il mannosio 6-fosfato",
  "Aggiunge la N-acetilglucosammina fosfato al mannosio",
  "Stacca il fosfato e lascia il mannosio libero sull'idrolasi",
  "Trasferisce il mannosio 6-fosfato dal dolicolo all'asparagina",
  "Lega l'idrolasi al recettore del mannosio sulla membrana",
  ], 0,
  "Prima una fosfotransferasi trasferisce N-acetilglucosammina fosfato da UDP-GlcNAc al mannosio (liberando UMP); poi la fosfodiesterasi stacca la N-acetilglucosammina e resta il mannosio 6-fosfato, il segnale per i lisosomi.")

q("u1203-053", C, "h", "194", "Una glicoproteina ricombinante usata come farmaco viene prodotta senza i residui terminali di acido sialico. Che cosa ti aspetti?", [
  "Emivita lunga: senza acido sialico sfugge ai recettori del fegato",
  "Nessun effetto: l'acido sialico serve solo al suo ripiegamento",
  "Indirizzamento ai lisosomi della cellula che la sta producendo",
  "Emivita breve: il fegato la riconosce e la toglie dal sangue",
  "Attività maggiore, perché espone i siti di legame per il bersaglio",
  ], 3,
  "Finché l'acido sialico è presente i recettori epatici non legano la glicoproteina; quando manca, i residui sottostanti esposti vengono riconosciuti e la proteina è catturata ed eliminata. Una proteina asialo nasce quindi già «vecchia» e ha vita media breve.")

# ── Steroidi (pp. 207–208) ───────────────────────────────────────────────
C = "d10-steroidi"

q("u1203-054", C, "f", "208", "Quale di queste molecole NON è un ormone steroideo?", [
  "Cortisolo",
  "Aldosterone",
  "Testosterone",
  "Estradiolo",
  "Adrenalina",
  ], 4,
  "Glucocorticoidi (cortisolo), mineralcorticoidi (aldosterone), androgeni (testosterone) ed estrogeni (estradiolo) derivano dal colesterolo; l'adrenalina è una catecolammina che deriva dalla tirosina (esempi specifici non nelle sbobine, Lehninger).")

q("u1203-055", C, "l", "207", "Nel nucleo steroideo i sei carboni delle saldature tra gli anelli (5, 8, 9, 10, 13, 14) sono asimmetrici. Quanti stereoisomeri sono teoricamente possibili?", [
  "6",
  "12",
  "32",
  "64",
  "128",
  ], 3,
  "Con n centri chirali gli stereoisomeri possibili sono 2ⁿ: 2⁶ = 64 (la sbobina lo scrive come «26», cioè 2 alla 6).")

q("u1203-056", C, "a", "208", "La sbobina dice che gli ormoni sessuali e della corticale del surrene hanno un ruolo nell'espressione genica. Che cosa lo rende possibile?", [
  "Sono idrofilici: legano recettori di membrana che fosforilano il DNA",
  "Sono idrofobici: attraversano la membrana e legano recettori interni",
  "Sono proteine: entrano nel nucleo dai pori come i fattori trascrizionali",
  "Sono polari: si sciolgono nel citosol e legano l'RNA polimerasi",
  "Sono isoprenoidi: si intercalano nel DNA tra le coppie di basi",
  ], 1,
  "Derivando dal colesterolo, gli ormoni steroidei sono idrofobici: attraversano la membrana plasmatica e si legano a recettori intracellulari che agiscono come fattori di trascrizione (il meccanismo non è nelle sbobine, Lehninger).")

# ── Digestione dei grassi (pp. 219–220) ──────────────────────────────────
C = "d12-digestione"

q("u1203-057", C, "f", "219", "In quale sede si riversano i sali biliari e gli enzimi idrolitici del pancreas per digerire i grassi?", [
  "Lume dello stomaco",
  "Intestino tenue",
  "Intestino crasso",
  "Lume dell'esofago",
  "Colecisti",
  ], 1,
  "La digestione e l'assorbimento dei grassi avvengono nell'intestino tenue, dove arrivano gli enzimi del pancreas e i sali biliari che emulsionano i lipidi.")

q("u1203-058", C, "h", "220", "Perché emulsionare i grassi con i sali biliari aumenta l'azione della lipasi pancreatica?", [
  "Moltiplica l'interfaccia olio-acqua, dove la lipasi si attiva",
  "Scioglie i trigliceridi in acqua, dove la lipasi li idrolizza",
  "Fornisce alla lipasi il Ca²⁺ che le serve come cofattore",
  "Trasforma i trigliceridi in esteri più facili da idrolizzare",
  "Attiva la lipasi con un taglio proteolitico, come la tripsina",
  ], 0,
  "La lipasi pancreatica si attiva solo all'interfaccia tra fase oleosa e fase acquosa (con un cambiamento conformazionale): le micelle formate dai sali biliari moltiplicano questa superficie. I trigliceridi non diventano solubili in acqua.")

q("u1203-059", C, "h", "219–220", "Un paziente ha un'insufficienza pancreatica esocrina, con bile normale. Che cosa ti aspetti per i grassi della dieta?", [
  "Ben digeriti, perché i sali biliari bastano a idrolizzarli",
  "Idrolizzati dalla bile, che contiene una sua lipasi",
  "Assorbiti come trigliceridi interi, senza essere idrolizzati",
  "Emulsionati ma poco idrolizzati, persi in parte con le feci",
  "Digeriti ma trasportati nel sangue soltanto dall'albumina",
  ], 3,
  "I sali biliari emulsionano ma non idrolizzano: senza lipasi pancreatica i legami estere dei trigliceridi non vengono scissi e i grassi non sono assorbiti, quindi finiscono nelle feci (steatorrea, termine non nelle sbobine).")

# ── Lipoproteine (pp. 220–222) ───────────────────────────────────────────
C = "d12-lipoproteine"

q("u1203-060", C, "m", "221", "Che cosa catalizza la lecitina-colesterolo aciltrasferasi (LCAT)?", [
  "Il passaggio dell'acido grasso in posizione 1 della lecitina al colesterolo",
  "L'idrolisi degli esteri del colesterolo in acidi grassi e colesterolo libero",
  "Il trasferimento della colina della lecitina all'OH in C3 del colesterolo",
  "L'idrolisi dei trigliceridi dei chilomicroni nei capillari dei tessuti",
  "Il passaggio dell'acido grasso in posizione 2 della lecitina al colesterolo",
  ], 4,
  "La LCAT prende l'acido grasso in posizione 2 della fosfatidilcolina e lo lega all'OH del colesterolo: si formano un estere del colesterolo e la lisolecitina. Nella tabella della sbobina è attivata dall'apo A-I.")

q("u1203-061", C, "h", "221–222", "Un paziente ha un deficit genetico di apoproteina C-II. Che cosa ti aspetti nel sangue?", [
  "LDL molto basse, perché l'apo C-II è il ligando del recettore LDL",
  "HDL molto alte, perché manca l'attivatore principale della LCAT",
  "Chilomicroni e VLDL carichi di trigliceridi non idrolizzati",
  "Chilomicroni assenti, perché l'apo C-II serve a formarli nell'intestino",
  "Trigliceridi bassi, perché l'apo C-II è un inibitore della lipasi",
  ], 2,
  "Nella tabella della sbobina l'apo C-II attiva la lipoproteina lipasi dei capillari: senza di essa i trigliceridi di chilomicroni e VLDL non vengono scissi e restano in circolo. Il ligando del recettore LDL è l'apo B-100, l'attivatore della LCAT l'apo A-I.",
  note="Sbobina di Biochimica I, p. 222: parla di «recettori dell'apo C-II» che bloccano la lipoproteina; l'apo C-II non ha un recettore proprio, è l'attivatore della lipoproteina lipasi ancorata all'endotelio (come dice correttamente la tabella di p. 221; Lehninger).")

q("u1203-062", C, "l", "221", "Quale apoproteina, presente in VLDL e LDL, interagisce con il recettore delle LDL?", [
  "Apo B-48",
  "Apo A-I",
  "Apo C-II",
  "Apo B-100",
  "Apo A-IV",
  ], 3,
  "Nella tabella della sbobina l'apo B-100, sintetizzata dal fegato, sta in VLDL e LDL e interagisce con il recettore LDL; la B-48 è intestinale e sta nei chilomicroni, la A-I attiva la LCAT, la C-II la lipoproteina lipasi, la D trasferisce gli esteri del colesterolo.")

q("u1203-063", C, "f", "221", "Perché le HDL sono chiamate «colesterolo buono» e le LDL «colesterolo cattivo»?", [
  "Le HDL portano colesterolo dal fegato ai tessuti, le LDL lo riportano indietro",
  "Le HDL trasportano solo trigliceridi, le LDL solo esteri del colesterolo",
  "Le HDL hanno poche proteine e alta densità, le LDL molte proteine",
  "Le HDL portano colesterolo dai tessuti al fegato, le LDL ai tessuti",
  "Le HDL sono di origine intestinale, le LDL di origine epatica",
  ], 3,
  "Le HDL, ricche di proteine, portano il colesterolo dai tessuti periferici al fegato ed evitano i depositi nelle placche; le LDL lo distribuiscono ai tessuti, nella direzione opposta.")

q("u1203-064", C, "a", "222", "Che cosa succede alle VLDL dopo che i capillari dei tessuti ne hanno estratto i trigliceridi?", [
  "Diventano IDL, che tornano al fegato o si riorganizzano in LDL",
  "Diventano chilomicroni, che tornano all'intestino per essere ricaricati",
  "Diventano HDL, che raccolgono il colesterolo dei tessuti periferici",
  "Si degradano nei capillari e cedono tutto il loro colesterolo ai tessuti",
  "Diventano VLDL più grandi, perché assorbono acqua dal plasma",
  ], 0,
  "Ciò che resta delle VLDL dopo l'azione della lipoproteina lipasi sono le IDL: tornano al fegato oppure si trasformano in LDL, che portano il colesterolo ai tessuti.")

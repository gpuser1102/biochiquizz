"""Giro 2026-12-05, blocco 2 – Biologia molecolare: argomenti meno coperti (degradazione di purine e
pirimidine, recettori/ligandi/effettori e analisi di Scatchard, citochine, TGF-β e terapia anti-HER,
spegnimento dei GPCR, calcio, vasopressina, glucagone e somatostatina, gusto, cellule del ferro e IRE/IRP,
regolazione della sintesi delle purine), da lezioni e appunti 2023/24."""
from bank_common import q as _q

S = "Biologia molecolare"


def q(*a, **k):
    k.setdefault("src", S)
    _q(*a, **k)


def A(p):
    return f"appunti 2023/24, p. {p}"


def L(n):
    return f"lezione {n}"


# ── Degradazione delle purine ───────────────────────────────────────────────
C = "bm9-degradazione"

q('u1205-101', C, 'm', L(9), "Secondo lo schema della lezione, su quali substrati agisce l'adenosina deaminasi, a differenza dell'AMP deaminasi?", [
  "Su adenosina, 2'-deossiadenosina e altri nucleosidi 6-amminopurinici",
  "Solo sull'AMP, che deamina a IMP liberando ione ammonio nel citosol",
  'Su guanosina e guanina, che converte direttamente in xantina nel fegato',
  'Su AMP, ADP e ATP, purché il ribosio sia già stato ridotto',
  "Su inosina e ipoxantina, che ossida a xantina usando l'O₂",
  ], 0,
  "Lo schema della lezione indica che l'adenosina deaminasi agisce su adenosina, 2'-deossiadenosina e altri nucleosidi 6-amminopurinici, mentre l'AMP deaminasi è specifica per l'AMP. Per questo, quando manca l'adenosina deaminasi, si accumula deossiadenosina.")

q('u1205-102', C, 'l', A(76), "Che rapporto c'è tra la forma deidrogenasi e la forma ossidasi della xantina ossidasi?", [
  'Sono isoenzimi codificati da due geni diversi ed espressi in tessuti molto diversi',
  'Stesso enzima: la deidrogenasi diventa ossidasi per ossidazione di SH o per proteolisi',
  'La deidrogenasi è un precursore inattivo, attivato da un taglio solo nel fegato',
  "L'ossidasi cede gli elettroni al NAD⁺, mentre la deidrogenasi li cede all'O₂ formando H₂O₂",
  "Differiscono per il metallo: molibdeno nell'ossidasi e rame nella deidrogenasi",
  ], 1,
  'È lo stesso enzima con modifiche post-sintetiche diverse: la forma deidrogenasi (accettore NAD⁺) si converte nella forma ossidasi (accettore O₂, con formazione di H₂O₂) per ossidazione di gruppi SH, in modo reversibile, o per proteolisi, in modo irreversibile. La direzione della conversione non è esplicita negli appunti.')

q('u1205-103', C, 'a', L(9), 'Quante molecole di O₂ consuma e quante di H₂O₂ produce la xantina ossidasi per portare una molecola di ipoxantina fino ad acido urico?', [
  "Una O₂ e una H₂O₂, perché l'ossidazione avviene in un solo passaggio",
  'Nessuna O₂: tutti gli elettroni vanno al NAD⁺, che diventa NADH',
  'Due O₂ e due H₂O₂, una coppia per ciascuna delle due ossidazioni',
  'Due O₂ e una H₂O₂, perché la seconda O₂ viene ridotta ad acqua',
  "Una O₂ e due H₂O₂, perché il secondo ossigeno viene dall'acqua",
  ], 2,
  "La xantina ossidasi catalizza due ossidazioni successive (ipoxantina → xantina → acido urico); in ciascuna l'accettore finale degli elettroni è l'O₂ e si forma H₂O₂. In tutto si consumano 2 O₂ e si producono 2 H₂O₂.")

q('u1205-104', C, 'h', L(9), 'Un paziente ha un deficit ereditario di xantina ossidasi. Quale quadro è coerente con la via di degradazione delle purine?', [
  'Iperuricemia con gotta precoce, per accumulo di PRPP e sintesi de novo accelerata',
  'Accumulo di deossiATP nei linfociti, con immunodeficienza combinata grave',
  "Aumento di β-alanina e β-amminoisobutirrato, per apertura dell'anello purinico",
  'Acido urico plasmatico molto basso, con più xantina e ipoxantina nelle urine',
  'Acido urico normale, perché la guanina deaminasi produce urato per altra via',
  ], 3,
  "Senza xantina ossidasi l'ipoxantina non diventa xantina e la xantina non diventa acido urico: l'urato crolla e si accumulano le due ossipurine, eliminate con le urine. Il quadro clinico (xantinuria, con possibili calcoli di xantina) non è nelle sbobine: è un'applicazione della via.")

# ── Degradazione delle pirimidine ───────────────────────────────────────────
C = "bm10-degradazione"

q('u1205-105', C, 'l', L(10), "Quale intermedio si forma dall'uracile quando la diidropirimidinasi apre l'anello del diidrouracile?", [
  'β-alanina libera, già prodotto finale della via',
  'N-carbammil-aspartato, come nella biosintesi',
  'Acido orotico, poi decarbossilato a uracile',
  'Malonil-semialdeide, con liberazione di urea',
  'N-carbammil-β-alanina (β-ureidopropionato)',
  ], 4,
  "L'idrolisi del diidrouracile apre l'anello tra le posizioni 3 e 4 e dà N-carbammil-β-alanina; solo un'ulteriore idrolisi del gruppo carbammilico libera β-alanina, NH₄⁺ e CO₂ (come per la timina, da cui si forma N-carbammil-β-amminoisobutirrato).",
  note="Sbobina di Biologia molecolare, lezione 10 (appunti 2023/24, p. 84): c'è scritto che dall'apertura dell'anello dell'uracile «si genera la molecola che prende il nome di β-alanina»; la versione corretta è che si forma N-carbammil-β-alanina, da cui la β-alanina si libera con l'idrolisi successiva (Lehninger, per analogia con la via della timina).")

q('u1205-106', C, 'm', L(10), 'Che destino può avere il β-amminoisobutirrato prodotto dalla degradazione della timina?', [
  'Viene ossidato ad acido urico dalla xantina ossidasi epatica',
  "Viene riciclato per ricostruire l'anello della timina nel DNA",
  'Viene convertito in succinil-CoA ed entra nel ciclo di Krebs',
  "Viene coniugato all'acido glucuronico ed escreto con la bile",
  'Viene usato dalla CPS II come donatore al posto della glutammina',
  ], 2,
  'La sbobina dice solo che i β-amminoacidi «possono essere eliminati o riconvertiti». Non è nelle sbobine (Lehninger): il β-amminoisobutirrato passa per la metilmalonil-semialdeide e diventa succinil-CoA, intermedio del ciclo di Krebs.')

q('u1205-107', C, 'm', L(10), "Nell'uomo, a quale livello avviene la deaminazione che trasforma la citosina in uracile durante il catabolismo?", [
  'Sul nucleoside: la citidina deaminasi converte la citidina in uridina',
  'Sulla base libera: una citosina deaminasi trasforma la citosina in uracile',
  'Sul nucleotide trifosfato: la CTP sintetasi lavora al contrario sul CTP',
  "Sull'anello già aperto: l'ammino si stacca dopo la diidropirimidinasi",
  'Sul DNA ancora integro, prima che le nucleasi lo digeriscano in frammenti',
  ], 0,
  "Nelle cellule umane la deaminazione avviene sul nucleoside (citidina → uridina, citidina deaminasi) o, per i deossiribonucleotidi, sul dCMP. Una citosina deaminasi che agisce sulla base libera esiste in batteri e funghi, non nell'uomo.",
  note="Sbobina di Biologia molecolare, lezione 10 (appunti 2023/24, p. 84): c'è scritto che la citosina è convertita in uracile dalla «citosina deaminasi»; la versione corretta è che nell'uomo la deaminazione avviene sul nucleoside, ad opera della citidina deaminasi (citidina → uridina), perché la citosina deaminasi della base libera è un enzima di batteri e funghi (testi di riferimento). All'esame «la citosina viene deaminata a uracile» è una semplificazione accettabile.")

q('u1205-108', C, 'a', L(10), "Perché l'escrezione urinaria di β-amminoisobutirrato aumenta nei pazienti sottoposti a chemioterapia o radioterapia?", [
  "Deriva dall'uracile dell'RNA, che questi trattamenti degradano più del DNA",
  'Deriva solo dalla timina, cioè dal DNA, e riflette la morte di molte cellule',
  'I trattamenti inibiscono la diidropirimidina deidrogenasi e la timina si accumula',
  'I trattamenti stimolano la sintesi de novo, che libera β-amminoisobutirrato',
  'Deriva dalle purine, la cui degradazione aumenta durante la lisi tumorale',
  ], 1,
  "Il β-amminoisobutirrato si forma solo dalla timina, base del DNA: se muoiono molte cellule il DNA viene degradato e il catabolita aumenta nelle urine. L'uso come indice del turnover del DNA non è nelle sbobine; se la deidrogenasi fosse inibita, il β-amminoisobutirrato calerebbe.")

q('u1205-109', C, 'h', L(10), 'Le purine in eccesso possono dare gotta, mentre per le pirimidine non esiste un equivalente clinico comune. Quale spiegazione è coerente con le due vie di degradazione?', [
  'Le pirimidine non vengono mai degradate: sono tutte recuperate dalle vie di salvataggio cellulari',
  "L'anello pirimidinico resta intatto ma viene coniugato al glucuronato e reso solubile",
  'I prodotti delle pirimidine sono insolubili, ma precipitano solo nel lume intestinale',
  "L'anello pirimidinico viene aperto e i prodotti (β-amminoacidi, NH₄⁺, CO₂) sono solubili",
  'Anche le pirimidine sono degradate ad acido urico, ma in quantità troppo piccole',
  ], 3,
  "Nelle purine l'anello resta chiuso e si arriva all'acido urico, poco solubile; nelle pirimidine l'anello viene ridotto e aperto e si ottengono β-amminoacidi, ammoniaca e CO₂, molto solubili. L'osservazione sulla solubilità non è nelle sbobine.")

# ── Regolazione della sintesi delle purine ──────────────────────────────────
C = "bm8-regolazione"

q('u1205-110', C, 'm', L(8), 'Come viene regolata la PRPP sintetasi (ribosio fosfato pirofosfochinasi), primo passaggio della sintesi delle purine?', [
  'Attivata dal PRPP che produce, inibita dalla glutammina, suo cosubstrato',
  "Attivata dall'IMP, che segnala alla cellula il bisogno di altri nucleotidi",
  "Inibita dal CTP e attivata dall'ATP, come l'aspartato transcarbamilasi",
  "Non è regolata: il controllo si esercita solo a livello dell'amidotransferasi",
  'Attivata dal fosfato inorganico, inibita a feedback dai nucleotidi purinici',
  ], 4,
  "Secondo la lezione il primo passaggio dipende dalla disponibilità del ribosio 5-fosfato, è attivato dal fosfato ed è inibito a feedback dai nucleotidi purinici, prodotti finali della via. Il CTP e l'ATP regolano invece l'aspartato transcarbamilasi delle pirimidine.")

q('u1205-111', C, 'h', A(72), "Per formare AMP dall'IMP serve GTP, per formare GMP serve ATP. Che conseguenza regolatoria ha questo «incrocio»?", [
  'Un eccesso di ATP inibisce la sintesi di GMP, e così prevalgono sempre i nucleotidi adenilici',
  'La cellula consuma più GTP che ATP, per cui i guanilici sono sempre i più abbondanti',
  'Un eccesso di ATP favorisce la sintesi di GMP, e viceversa: i due pool restano bilanciati',
  "Le due vie si escludono: quando una è attiva, l'altra si ferma per mancanza di energia",
  "Nessuna: GTP e ATP sono intercambiabili e ciascuna via usa l'uno o l'altro",
  ], 2,
  "Il GTP fornisce l'energia all'adenilosuccinato sintetasi e l'ATP alla sintesi del GMP: abbondanza di adenilici spinge la produzione di guanilici e viceversa, contribuendo a mantenere costante il rapporto (adenilici 4–6 volte i guanilici). Il concetto di regolazione «reciproca» non è esplicito nelle sbobine (Lehninger).")

q('u1205-112', C, 'm', A(73), "Quali enzimi riconvertono in IMP, rispettivamente, il GMP e l'AMP in eccesso?", [
  'GMP reduttasi, che usa NADPH, e AMP deaminasi, che libera NH₄⁺',
  'IMP deidrogenasi, che usa NAD⁺, e adenilosuccinato liasi con fumarato',
  'Guanina deaminasi, che dà xantina, e adenosina deaminasi, che dà inosina',
  "HGPRT, che usa il PRPP, e APRT, che trasferisce l'adenina sul ribosio",
  'GMP sintetasi, che usa glutammina, e adenilosuccinato sintetasi con GTP',
  ], 0,
  "La GMP reduttasi riduce il GMP a IMP con NADPH (eliminando l'ammino in posizione 2); l'AMP deaminasi idrolizza l'ammino dell'AMP dando IMP e NH₄⁺. Entrambe sono regolate in modo stringente: il GTP attiva la reduttasi, K⁺ e ATP attivano la deaminasi.",
  note='Sbobina di Biologia molecolare, lezione 8 (appunti 2023/24, p. 73): gli enzimi sono chiamati «guanina reduttasi» e «adenina deaminasi»; la versione corretta è GMP reduttasi e AMP deaminasi, perché agiscono sui nucleotidi e non sulle basi libere (Lehninger). Poche righe dopo la stessa pagina usa i nomi corretti.')

# ── Recettori, ligandi ed effettori ─────────────────────────────────────────
C = "bm1-intra-superficie"

q('u1205-113', C, 'f', A(13), 'Quale effettore, secondo gli appunti, abbassa la concentrazione dei nucleotidi ciclici nella cellula?', [
  "L'adenilato ciclasi",
  'La guanilato ciclasi',
  'La fosfolipasi C',
  'La fosfodiesterasi',
  'La proteina chinasi A',
  ], 3,
  'Tra gli effettori elencati negli appunti, le nucleotide ciclasi aumentano cAMP e cGMP, mentre le fosfodiesterasi li idrolizzano e ne abbassano la concentrazione.')

q('u1205-114', C, 'f', A(12), 'In quale classe di ormoni gli appunti collocano la vitamina D?', [
  "Ammine, derivate dall'amminoacido tirosina",
  'Ormoni steroidei, derivati dal colesterolo',
  'Ormoni peptidici, derivati da un pre-ormone',
  'Amminoacidi, come glicina e glutammato',
  "Eicosanoidi, derivati dall'acido arachidonico",
  ], 1,
  'Gli appunti elencano tra gli steroidi, che hanno come precursore comune il colesterolo, progesterone, estradiolo, testosterone, cortisolo, aldosterone e vitamina D.')

q('u1205-115', C, 'm', A(13), 'Quale di queste molecole NON è un secondo messaggero tra quelli citati negli appunti?', [
  'Lo ione Ca²⁺',
  'Il cAMP',
  'Il diacilglicerolo',
  'Il PIP₃',
  'La subunità Gα',
  ], 4,
  "Gli appunti citano come secondi messaggeri ioni (Ca²⁺), nucleotidi ciclici (cAMP, cGMP) e fosfolipidi (DAG, PIP₃): piccole molecole la cui concentrazione varia e amplifica il segnale. La Gα è una proteina trasduttrice che attiva l'effettore, non un secondo messaggero.")

q('u1205-116', C, 'a', A(13), 'In quale caso il recettore funziona anche da effettore, secondo gli appunti?', [
  "Nel recettore β-adrenergico, che attiva da solo l'adenilato ciclasi senza intermediari",
  'Nel recettore per le citochine, che fosforila STAT con un dominio chinasico proprio',
  'Nel tirosin-chinasico, che lega il fattore fuori e fosforila col dominio citosolico',
  'Nel recettore muscarinico, che apre i canali del K⁺ senza bisogno della proteina G',
  'Nel recettore dei glucocorticoidi, che fosforila i fattori di trascrizione nel nucleo',
  ], 2,
  'Un recettore transmembrana con dominio extracellulare di legame e dominio citosolico catalitico, come il tirosin-chinasico, è esso stesso effettore. Il β-adrenergico e il muscarinico agiscono tramite proteine G, il recettore per le citochine non ha attività enzimatica (usa JAK), quello dei glucocorticoidi è un regolatore trascrizionale.')

# ── Interazione recettore-ligando ───────────────────────────────────────────
C = "bm1-recettore-ligando"

q('u1205-117', C, 'f', A(9), "Nell'analisi di Scatchard, come si scompone l'ormone totale aggiunto al sistema?", [
  'Ormone libero più ormone legato al recettore',
  'Ormone legato più recettori rimasti liberi in membrana',
  'Recettori liberi più recettori occupati',
  'Ormone libero meno ormone legato',
  'Ormone legato diviso ormone libero',
  ], 0,
  "Durante la reazione l'ormone totale è la somma di quello libero [L] e di quello legato nel complesso [RL]. La somma di recettori liberi e occupati dà invece Bmax.")

q('u1205-118', C, 'a', A(10), 'Un recettore ha Kd = 5 nM. Quando metà dei siti è occupata ([RL] = Bmax/2), quanto vale la concentrazione di ligando libero?', [
  '2,5 nM',
  '5 nM',
  '10 nM',
  '0,2 nM',
  'Dipende da Bmax',
  ], 1,
  'Se metà dei siti è occupata, [R] = [RL]; da Ka = [RL]/([R][L]) si ricava [L] = 1/Ka = Kd. La Kd è quindi la concentrazione di ligando libero che occupa metà dei siti, indipendentemente da Bmax (il passaggio non è esplicito nelle sbobine).')

q('u1205-119', C, 'a', A(10), "In un grafico di Scatchard ([RL]/[L] contro [RL]) la retta incontra l'asse del legato a Bmax = 200 fmol e ha pendenza −0,1 nM⁻¹. Quanto vale l'intercetta sull'asse delle ordinate?", [
  '2000 fmol/nM',
  '0,1 fmol/nM',
  '200 fmol/nM',
  '20 fmol/nM',
  '10 fmol/nM',
  ], 3,
  "Dall'equazione [RL]/[L] = (Bmax − [RL])/Kd, la pendenza −1/Kd = −0,1 nM⁻¹ dà Kd = 10 nM; per [RL] = 0 l'intercetta vale Bmax/Kd = 200/10 = 20 fmol/nM.")

q('u1205-120', C, 'h', A(15), 'I recettori canale per i neurotrasmettitori hanno affinità basse (micromolare-millimolare), molto minori dei recettori catalitici (picomolare). Perché è un vantaggio nella sinapsi?', [
  "L'affinità bassa permette al trasmettitore di raggiungere recettori lontani, in modo endocrino",
  'Con affinità bassa il recettore resta occupato a lungo e la risposta si prolunga per minuti od ore',
  "L'affinità bassa protegge il trasmettitore dall'idrolisi da parte degli ecto-enzimi della fessura",
  "L'affinità bassa compensa il numero ridottissimo di molecole liberate da ogni singola vescicola",
  'Il trasmettitore è concentratissimo nella fessura e, diluito, si stacca subito: segnale breve',
  ], 4,
  "Nella fessura sinaptica la concentrazione locale del neurotrasmettitore è altissima e basta a occupare i recettori; appena diffonde o viene degradato, l'equilibrio si sposta verso la forma dissociata e il segnale si spegne rapidamente, come richiede la trasmissione nervosa.")

# ── Recettori per le citochine ──────────────────────────────────────────────
C = "bm2-citochine"

q('u1205-121', C, 'a', A(35), 'Oltre alla via Jak-Stat, quale altra via possono attivare i recettori per le citochine secondo gli appunti?', [
  "L'adenilato ciclasi, tramite una Gαs associata al recettore",
  'La guanilato ciclasi citosolica, che contiene un gruppo eme',
  'La fosfatidilinositolo 3-chinasi, che forma PIP₃ e attiva la PKB',
  'La via delle Smad, fosforilate su serina dal recettore stesso',
  'La fosfolipasi Cβ, tramite una proteina Gq trimerica associata al recettore',
  ], 2,
  'Gli appunti elencano tra gli attivatori della PI3K i recettori tirosin-chinasici, i recettori per le citochine e i dimeri βγ delle proteine G: il PIP₃ prodotto attiva la PKB, che promuove la sopravvivenza cellulare.')

q('u1205-122', C, 'h', L(2), "Nei precursori eritroidi di un paziente la JAK associata al recettore dell'eritropoietina è mutata e resta attiva anche senza ligando. Che cosa ci si aspetta?", [
  'STAT viene attivata di continuo e i globuli rossi proliferano anche con EPO bassa',
  'Il recettore non riesce a dimerizzare e la via resta spenta, con anemia grave',
  'Le Smad si accumulano nel nucleo e bloccano la proliferazione dei precursori',
  "La proliferazione dipende ancora di più dall'EPO, che deve salire molto per compensare",
  'Il recettore si autofosforila come un RTK e non ha più bisogno di nessuna JAK',
  ], 0,
  "Nella via Jak-Stat è JAK a fosforilare il recettore, che richiama STAT e la fa migrare nel nucleo; se JAK è sempre attiva, i geni della proliferazione sono accesi anche senza eritropoietina. L'esempio clinico (mutazione JAK2 V617F della policitemia vera) non è nelle sbobine.")

q('u1205-123', C, 'l', A(21), 'Dove riconoscono il DNA i fattori di trascrizione attivati dai recettori, come STAT, secondo gli appunti?', [
  'Su sequenze ripetute nel solco minore dei telomeri dei cromosomi',
  "Sulle giunzioni introne-esone dell'mRNA già maturo",
  'Su isole CpG metilate nelle regioni intergeniche',
  'Su sequenze consenso nel solco maggiore, sul promotore',
  "Sulle regioni 3' non tradotte dei messaggeri",
  ], 3,
  'Gli appunti spiegano che quasi tutti i recettori attivano, direttamente o indirettamente, fattori di trascrizione che entrano nel nucleo e riconoscono sequenze consenso specifiche nel solco maggiore, sul promotore dei geni bersaglio.')

# ── Recettori serin/treonin-chinasici ───────────────────────────────────────
C = "bm2-sertre"

q('u1205-124', C, 'a', L(2), 'Una cellula esprime, accanto al recettore normale del TGF-β, una forma mutata che lega il ligando e dimerizza ma ha il dominio C-terminale inattivo. Che cosa ci si aspetta?', [
  'Il recettore mutato si fosforila su tirosina e attiva la via di Ras al posto delle proteine Smad',
  'Molti dimeri sono misti e non si fosforilano: le Smad si attivano poco e la risposta cala',
  'Le Smad legano il DNA anche senza ligando, perché la loro affinità aumenta da sola',
  'Nessun effetto: basta una sola subunità catalitica attiva per fosforilare tutte le Smad',
  'Il TGF-β non si lega più, perché il sito di legame sta nel dominio C-terminale',
  ], 1,
  'Il recettore si attiva dimerizzando e autofosforilandosi su serina e treonina col dominio C-terminale catalitico; solo allora attiva le Smad. Se una parte dei dimeri contiene la subunità inattiva, la fosforilazione manca e la risposta cala: la forma mutata agisce da «dominante negativo» (termine non nelle sbobine). Il ligando si lega al dominio N-terminale.')

# ── Recettori come bersaglio terapeutico ────────────────────────────────────
C = "bm2-terapia"

q('u1205-125', C, 'f', A(20), "Come viene prodotto il trastuzumab, l'anticorpo monoclonale contro HER2, secondo gli appunti?", [
  'Per sintesi chimica in fase solida',
  'Per estrazione dal siero di pazienti',
  'Per estrazione da pancreas porcino',
  'Per fermentazione di colture fungine',
  'In maniera ricombinante',
  ], 4,
  "Gli appunti precisano che il trastuzumab, anticorpo monoclonale diretto soprattutto contro HER2, viene prodotto in maniera ricombinante. Il pancreas porcino era la fonte storica dell'insulina.")

# ── Spegnimento e desensibilizzazione dei GPCR ──────────────────────────────
C = "bm3-spegnimento"

q('u1205-126', C, 'f', A(24), "Un recettore a sette eliche ha ancora l'agonista legato ma non attiva più la proteina G. Con quali due termini la sbobina chiama questo fenomeno?", [
  'Amplificazione o trasduzione',
  'Internalizzazione o riciclo',
  'Desensibilizzazione o adattamento',
  'Sensibilizzazione o potenziamento',
  'Dimerizzazione o inattivazione',
  ], 2,
  "Gli appunti parlano di desensibilizzazione «o adattamento»: anche se lo stimolo persiste, il recettore non attiva più la risposta, per fosforilazione della coda C-terminale (PKA, βARK) e legame della β-arrestina. L'internalizzazione è uno dei meccanismi, non il nome del fenomeno. Attenzione: nella lezione sulla vista «adattamento visivo» indica il contrario, cioè il recupero della sensibilità quando la rodopsina si defosforila.")

q('u1205-127', C, 'h', A(25), 'Gli appunti descrivono due chinasi che fosforilano la coda C-terminale del recettore β-adrenergico: la PKA, attivata dal cAMP, e la βARK, richiamata dalle βγ. Che differenza funzionale ne deriva?', [
  "La βARK colpisce i recettori occupati dall'agonista; la PKA, via cAMP, anche quelli non occupati",
  'La PKA colpisce solo i recettori occupati; la βARK agisce su tutti i recettori presenti nella membrana',
  'La βARK attiva il recettore; la PKA lo spegne legandosi direttamente al posto della β-arrestina',
  'Entrambe agiscono solo sui recettori già internalizzati nelle vescicole di endocitosi',
  "La PKA agisce sulla Gα accelerandone la GTPasi; la βARK agisce sull'adenilato ciclasi",
  ], 0,
  "La βARK è richiamata dalle βγ liberate dal recettore stesso e fosforila i recettori occupati dall'agonista, preparando il legame della β-arrestina; la PKA, attivata dal cAMP, può fosforilare anche recettori non stimolati. Le definizioni di desensibilizzazione «omologa» ed «eterologa» non sono nelle sbobine.")

# ── Vasopressina ────────────────────────────────────────────────────────────
C = "bm6-vasopressina"

q('u1205-128', C, 'f', A(49), 'Su quale tratto del rene agisce la vasopressina secondo la sbobina?', [
  'Sul glomerulo, dove riduce la velocità di filtrazione glomerulare',
  'Sul tubulo prossimale, dove riassorbe glucosio e amminoacidi filtrati',
  "Sull'ansa di Henle, dove secerne attivamente sodio nel lume",
  'Sul tubulo renale distale, dove aumenta il riassorbimento di acqua',
  "Sull'arteriola afferente, dove stimola il rilascio di renina",
  ], 3,
  "La sbobina indica il tubulo renale distale: lì la vasopressina, tramite recettore a 7 eliche, Gs, cAMP e PKA, porta l'acquaporina in membrana e aumenta il riassorbimento di acqua. Non è nelle sbobine: la sede principale è il dotto collettore (Lehninger).",
  note="Sbobina di Biologia molecolare, lezione 6 (appunti 2023/24, p. 49): si parla di «tubo renale distale»; la sede principale d'azione è il dotto collettore (con la parte finale del tubulo distale), dove si trova l'acquaporina 2 (Lehninger): semplificazione accettabile all'esame. Negli appunti, a p. 36, c'è anche scritto che la vasopressina controlla il riassorbimento di acqua «a livello delle arteriole renali»: è un errore, l'acqua si riassorbe nei tubuli e nei dotti collettori.")

q('u1205-129', C, 'm', A(49), "Una persona beve in poco tempo molti litri d'acqua e l'osmolarità plasmatica scende. Che cosa succede alla vasopressina e alle urine?", [
  'La secrezione aumenta e si producono urine scarse e concentrate',
  'La secrezione cala e si producono urine abbondanti e diluite',
  'La secrezione cala, ma le acquaporine restano tutte in membrana',
  'La secrezione non cambia, perché risponde solo ai barocettori',
  "La secrezione aumenta, ma l'ANP blocca il suo recettore renale",
  ], 1,
  "La vasopressina è liberata quando gli osmocettori rilevano un'osmolarità alta o i barocettori un calo di pressione. Con osmolarità bassa la secrezione cala, l'acquaporina non viene portata in membrana e l'acqua in eccesso viene eliminata con urine diluite.")

q('u1205-130', C, 'a', A(49), "Un peptide impedisce alla PKA di legarsi alle AKAP, senza toccarne l'attività catalitica. Che effetto ha sulla risposta del tubulo renale alla vasopressina?", [
  "Il cAMP non si forma, perché le AKAP servono ad attivare l'adenilato ciclasi",
  'La risposta aumenta, perché la PKA libera nel citosol fosforila più bersagli',
  'Le acquaporine si inseriscono comunque, perché la PKA non è affatto necessaria a questo',
  'La vasopressina non si lega più, perché le AKAP fanno parte del suo recettore',
  'Il cAMP sale, ma la PKA non è vicina alle vescicole: meno acquaporine in membrana',
  ], 4,
  "Le AKAP ancorano la PKA in membrana e sulle vescicole che portano l'acquaporina: la vicinanza al bersaglio rende la fosforilazione rapida ed efficiente. Senza ancoraggio il cAMP aumenta comunque, ma l'inserimento delle acquaporine è meno efficace.")

q('u1205-131', C, 'h', A(49), 'Un paziente produce grandi volumi di urina diluita; la vasopressina plasmatica è alta e somministrarne altra non serve. Quale difetto è più coerente?', [
  'Un danno dei nuclei ipotalamici che riduce la sintesi di vasopressina',
  'Un eccesso di aldosterone che aumenta il riassorbimento di Na⁺',
  'Un difetto del recettore renale della vasopressina o della via Gs-cAMP',
  "Un'ipersecrezione di ANP, che riduce il riassorbimento renale di sodio",
  "Un difetto della neuroipofisi che non libera l'ormone in circolo",
  ], 2,
  "Se l'ormone c'è, è alto ma non agisce, il difetto è a valle: recettore a 7 eliche, Gs, cAMP, PKA o acquaporina. Un difetto di produzione o di rilascio (ipotalamo, neuroipofisi) darebbe vasopressina bassa e risponderebbe all'ormone somministrato. Il quadro (diabete insipido nefrogenico) non è nelle sbobine.")

# ── IRE/IRP ─────────────────────────────────────────────────────────────────
C = "bm11-ireirp"

q('u1205-132', C, 'l', L(11), "Come sono disposti gli IRE all'estremità 3' di un mRNA e come agiscono quando legano le IRP?", [
  'In più copie; proteggono il messaggero dalle esonucleasi e lo stabilizzano',
  'In copia singola; impediscono al ribosoma di accedere e bloccano la traduzione',
  'In più copie; richiamano le esonucleasi e accelerano la degradazione',
  'In copia singola; promuovono lo splicing alternativo del pre-mRNA nel nucleo',
  "In più copie; spostano il codone di inizio a valle dell'ultima forcina",
  ], 0,
  "Al 3' gli IRE sono generalmente in più copie: il legame delle IRP rende il messaggero meno disponibile alle esonucleasi e ne aumenta la stabilità (es. recettore della transferrina). Al 5' c'è un solo IRE, e l'IRP legata blocca l'accesso del ribosoma.")

q('u1205-133', C, 'a', L(11), 'In una cellula ricca di ferro, una IRP1 mutata non riesce più ad assemblare il cluster Fe-S. Quali conseguenze sono attese?', [
  'Si comporta solo da aconitasi: ferritina alta e recettore basso, come con molto ferro',
  'Viene degradata dal proteasoma come accade alla IRP2, e così tutti gli IRE restano liberi',
  "Lega solo gli IRE al 3', mentre la ferritina viene tradotta normalmente",
  'Lega gli IRE come in carenza: poca ferritina, più recettore, niente aconitasi citosolica',
  "Perde l'affinità per gli IRE e attiva la traduzione dell'mRNA del recettore",
  ], 3,
  "Il cluster Fe-S trasforma la IRP1 in aconitasi 1 citosolica e le impedisce di legare gli IRE. Senza cluster la proteina resta nella forma che lega gli IRE anche con ferro abbondante: blocca la traduzione della ferritina (IRE al 5'), stabilizza l'mRNA del recettore della transferrina (IRE al 3') e perde l'attività aconitasica.")

q('u1205-134', C, 'h', L(11), "Una mutazione dell'IRE al 5' dell'mRNA della ferritina L impedisce il legame delle IRP. Quale quadro ci si aspetta?", [
  'Ferritina mai sintetizzata, perché il ribosoma non riconosce più quel messaggero modificato',
  'Ferritina sintetizzata anche con poco ferro: ferritina alta senza sovraccarico di ferro',
  "Messaggero della ferritina degradato più in fretta, perché manca la protezione al 3'",
  'Recettore della transferrina non più stabilizzato, con carenza di ferro nella cellula',
  "Sovraccarico di ferro in fegato e cuore, per perdita del controllo dell'epcidina",
  ], 1,
  "Con l'IRE al 5' alterato le IRP non possono più bloccare la traduzione: la ferritina viene prodotta anche quando il ferro scarseggia e la ferritina circolante è alta senza che i depositi di ferro siano aumentati. Il quadro clinico (sindrome iperferritinemia-cataratta) non è nelle sbobine.")

# ── Cellule che assorbono e rilasciano ferro ────────────────────────────────
C = "bm11-cellule"

q('u1205-135', C, 'f', A(102), "Che cosa fanno le ferro reduttasi sulla membrana dell'enterocita?", [
  'Ossidano il Fe²⁺ a Fe³⁺ per caricarlo sulla transferrina',
  'Esportano il ferro nel sangue al posto della ferroportina',
  "Legano l'eme alimentare e ne liberano il ferro nel lume",
  'Depositano il ferro già ridotto dentro la ferritina',
  'Riducono il Fe³⁺ a Fe²⁺, la forma trasportata dal DMT1',
  ], 4,
  "Il DMT1 trasporta solo cationi bivalenti: le ferro reduttasi di membrana riducono il Fe³⁺ alimentare a Fe²⁺ per facilitarne l'assorbimento. Il nome della reduttasi duodenale (Dcytb) non è nelle sbobine.")

q('u1205-136', C, 'm', A(98), 'Un paziente in terapia cronica con inibitori della pompa protonica gastrica sviluppa carenza di ferro. Quale spiegazione è coerente con gli appunti?', [
  "Gli inibitori bloccano la ferroportina dell'enterocita, come fa l'epcidina",
  "L'acidità serve a ossidare il Fe²⁺ a Fe³⁺, l'unica forma che viene assorbita",
  'Con meno acido si forma meno Fe²⁺, la forma solubile che il DMT1 trasporta',
  "Senza acido aumenta l'epcidina e il ferro resta intrappolato nei macrofagi",
  "L'acido gastrico serve a staccare il ferro dalla transferrina alimentare",
  ], 2,
  "Gli appunti ricordano che il Fe²⁺ è più solubile e biodisponibile del Fe³⁺ e che la riduzione è favorita dal pH acido; l'enterocita assorbe il ferro come Fe²⁺ tramite DMT1. Ridurre l'acidità gastrica sfavorisce questa forma. L'esempio farmacologico non è nelle sbobine.")

q('u1205-137', C, 'a', A(102), 'In un paziente manca la ceruloplasmina. Che cosa succede al ferro nelle cellule che lo rilasciano, come epatociti e macrofagi?', [
  'Il ferro esportato non viene ossidato per la transferrina: resta nelle cellule, cala nel plasma',
  'Il ferro esce più facilmente, perché la ferroportina non è più frenata dalla ceruloplasmina plasmatica',
  'Il DMT1 smette di funzionare e le cellule non riescono più a captare ferro dal plasma',
  'La ferritina non ossida più il ferro e il deposito si svuota rapidamente nel plasma',
  'Il ferro viene caricato sulla transferrina come Fe²⁺, senza alcuna conseguenza',
  ], 0,
  'La ferroportina esporta il ferro in forma ridotta; ceruloplasmina (ed efestina) lo ossidano a Fe³⁺ perché la transferrina possa legarlo. Senza ceruloplasmina il rilascio da epatociti e macrofagi è inefficace: ferro in eccesso nelle cellule e ferro plasmatico basso. La malattia (aceruloplasminemia) non è nelle sbobine.')

# ── Glucagone e somatostatina ───────────────────────────────────────────────
C = "bm5-glucagone"

q('u1205-138', C, 'f', L(5), 'Dove viene inattivato il glucagone e quanto resta in circolo, secondo la lezione?', [
  'Nel rene; resta in circolo per giorni',
  'Nel muscolo; ha una vita di molte ore',
  'Nel pancreas; quasi non entra in circolo',
  'Nel fegato; ha una vita breve in circolo',
  'Nel tessuto adiposo; vi si accumula a lungo',
  ], 3,
  'La lezione riassume: il glucagone è secreto come pro-glucagone dalle cellule α, agisce tramite recettori e cAMP ed è inattivato nel fegato, con una vita breve in circolo.')

q('u1205-139', C, 'm', A(44), "Che effetto ha il glucagone sull'acetil-CoA carbossilasi epatica?", [
  'Ne provoca la defosforilazione, che la attiva e accelera la sintesi degli acidi grassi',
  'Ne provoca la fosforilazione, che la inattiva e frena la sintesi degli acidi grassi',
  'Ne aumenta la trascrizione tramite CREB, per produrre più malonil-CoA',
  'La attiva allostericamente tramite il citrato che esce dal mitocondrio',
  "Nessuno: l'enzima è regolato soltanto dall'insulina, mai dal glucagone",
  ], 1,
  "Gli appunti spiegano che, con poco glucosio, la via glucagone-cAMP porta alla fosforilazione dell'acetil-CoA carbossilasi, che così è inattiva; l'insulina, tramite la fosfoproteina fosfatasi, la defosforila e la riattiva.",
  note="Sbobina di Biologia molecolare, appunti 2023/24 (p. 44): la fosforilazione dell'acetil-CoA carbossilasi è attribuita direttamente alla PKA; secondo il Lehninger la fosforilazione inattivante, innescata da glucagone e adrenalina, è catalizzata soprattutto dalla AMPK. Semplificazione accettabile se si dice «fosforilazione in risposta al glucagone».")

q('u1205-140', C, 'l', A(42), "Quale residuo dell'enzima tandem epatico (PFK-2/FBPasi-2) viene fosforilato dalla PKA attivata dal glucagone?", [
  'La serina 14',
  'La treonina 183',
  'La tirosina 185',
  'La serina 40',
  'La serina 32',
  ], 4,
  "La PKA fosforila la serina 32 dell'enzima bifunzionale: si accende l'attività bisfosfatasica e il fruttosio 2,6-bisfosfato cala. La serina 14 è quella della glicogeno fosforilasi, Thr183/Tyr185 quelli della MAP chinasi, la serina 40 quella della tirosina idrossilasi.")

q('u1205-141', C, 'a', A(43), 'Dopo 36 ore di digiuno il glucagone è alto. Quale combinazione di effetti gli attribuiscono gli appunti?', [
  'Glicogenosintesi epatica, lipolisi adiposa e glicolisi epatica aumentata',
  'Gluconeogenesi, sintesi di acidi grassi e aumento del fruttosio 2,6-bisfosfato',
  'Gluconeogenesi, lipolisi adiposa e chetogenesi come fonte per il cervello',
  'Glicolisi epatica, chetogenesi e attivazione della piruvato chinasi L',
  'Lipogenesi adiposa, glicogenolisi epatica e inibizione della chetogenesi',
  ], 2,
  'Il glucagone stimola gluconeogenesi e glicogenolisi epatica, mobilizza gli acidi grassi (fosforilazione di lipasi e perilipina) e stimola la chetogenesi, fonte alternativa per il cervello in ipoglicemia; inibisce glicolisi, glicogenosintesi e piruvato chinasi L.')

q('u1205-142', C, 'm', L(5), 'Quale ruolo attribuisce la lezione alla somatostatina, terzo ormone delle isole pancreatiche?', [
  'Insieme al glucagone, controlla la secrezione di insulina',
  'Stimola la glicogenolisi epatica al posto del glucagone, nel digiuno',
  'È il precursore da cui viene tagliato il pro-glucagone',
  'È prodotta dalle cellule β insieme al peptide C',
  "Attiva il recettore tirosin-chinasico dell'insulina",
  ], 0,
  'La lezione elenca insulina, glucagone e somatostatina e dice che glucagone e somatostatina controllano la secrezione di insulina per bilanciare la glicemia. Non è nelle sbobine: la somatostatina è prodotta dalle cellule δ e inibisce la secrezione sia di insulina sia di glucagone (Lehninger).')

# ── Gusto ───────────────────────────────────────────────────────────────────
C = "bm7-gusto"

q('u1205-143', C, 'm', A(59), 'Gli appunti dicono che tutti i sapori sono percepiti tramite recettori a 7 eliche accoppiati a proteine G. Che cosa è più corretto?', [
  'Tutti e cinque i sapori usano la gustducina e la stessa via del cAMP e della PKA',
  "Solo l'amaro usa GPCR; dolce e umami passano per canali cationici della membrana apicale",
  'Salato e acido usano GPCR accoppiati a Gq; dolce e amaro usano canali ionici',
  'Dolce, amaro e umami usano GPCR; salato e acido passano soprattutto per canali ionici',
  "Nessun sapore usa GPCR: la gustducina agisce sui canali del K⁺ dall'esterno",
  ], 3,
  "I sapori ben caratterizzati nelle sbobine (dolce e amaro) passano per GPCR e gustducina, come l'umami; salato (Na⁺) e acido (H⁺) depolarizzano la cellula soprattutto entrando attraverso canali ionici.",
  note="Sbobina di Biologia molecolare, lezione 7 (appunti 2023/24, p. 59): c'è scritto che «la percezione dei sapori avviene con lo stesso meccanismo», cioè con recettori a 7 eliche accoppiati a proteine G; la versione corretta è che solo dolce, amaro e umami usano GPCR, mentre salato e acido sono mediati da canali ionici (Lehninger).")

q('u1205-144', C, 'h', A(60), 'In una cellula del gusto si blocca selettivamente la PKA. Secondo le vie descritte negli appunti, che cosa succede alla percezione del dolce?', [
  'Zucchero e dolcificante sono percepiti normalmente, perché al posto della PKA subentra la PKC',
  'Lo zucchero è percepito meno, mentre il dolcificante artificiale agisce ancora via PKC',
  'Il dolcificante non è più percepito, mentre lo zucchero agisce ancora tramite la PLC',
  'Nessuno dei due è più percepito, perché il cAMP serve anche alla via della PLC',
  'La percezione aumenta, perché i canali del K⁺ restano aperti più a lungo del solito',
  ], 1,
  'Per lo zucchero gli appunti descrivono gustducina α → adenilato ciclasi → cAMP → PKA, che chiude i canali del K⁺; il dolcificante artificiale usa le βγ della gustducina → PLC → PKC, che chiude gli stessi canali. Bloccando la PKA si perde solo la prima via.')

q('u1205-145', C, 'f', A(59), "Quale molecola corrisponde, nell'elenco degli appunti, al quinto sapore (umami)?", [
  'Il glucosio',
  'Lo ione Na⁺',
  'Lo ione H⁺',
  'Il saccarosio',
  'Il glutammato',
  ], 4,
  'Gli appunti elencano amaro, acido, salato, «glutammato» e dolce: il sapore umami è quello del glutammato.')

# ── Calcio come secondo messaggero ──────────────────────────────────────────
C = "bm4-calcio"

q('u1205-146', C, 'a', L(4), 'La lezione dice che il Ca²⁺ viene pompato nella matrice mitocondriale da Ca²⁺-ATPasi. Come entra in realtà il Ca²⁺ nel mitocondrio?', [
  'Attraverso una Ca²⁺-ATPasi uguale a quella del reticolo sarcoplasmatico',
  'In antiporto con il K⁺, che esce dalla matrice secondo il suo gradiente',
  'Attraverso un uniporto, spinto dal potenziale negativo della matrice',
  'Legato alla calmodulina, che lo trasporta attraverso le due membrane',
  'Attraverso un recettore per la rianodina della membrana interna',
  ], 2,
  'Il Ca²⁺ entra nella matrice attraverso un uniporto della membrana interna (MCU), spinto dal potenziale elettrico creato dalla catena respiratoria, che rende la matrice negativa. Le Ca²⁺-ATPasi pompano il Ca²⁺ fuori dalla cellula e dentro il reticolo.',
  note="Sbobina di Biologia molecolare, lezione 4 (appunti 2023/24, p. 32): c'è scritto che esistono «pompe calcio ATPasi che pompano attivamente il calcio all'interno del reticolo sarcoplasmatico delle cellule muscolari e della matrice mitocondriale»; la versione corretta è che il Ca²⁺ entra nel mitocondrio tramite un uniporto (MCU) spinto dal potenziale di membrana mitocondriale, mentre le Ca²⁺-ATPasi stanno sulla membrana plasmatica e sul reticolo (Lehninger).")

q('u1205-147', C, 'h', L(4), 'La digossina inibisce la Na⁺/K⁺-ATPasi delle cellule cardiache e il Na⁺ intracellulare sale. Perché aumenta anche il Ca²⁺ citosolico?', [
  "Il gradiente del Na⁺ si riduce e l'antiporto Na⁺/Ca²⁺ porta fuori meno Ca²⁺",
  "Il Na⁺ apre direttamente i recettori per l'IP₃ del reticolo endoplasmatico liscio",
  'Il Na⁺ inibisce la Ca²⁺-ATPasi competendo per il sito di legame del Ca²⁺',
  'Il Na⁺ si lega alla calmodulina e ne sposta il Ca²⁺ verso il citosol',
  'Il Na⁺ attiva la fosfolipasi C e quindi la produzione di IP₃ nel citosol',
  ], 0,
  "L'antiporto espelle il Ca²⁺ sfruttando l'energia del Na⁺ che entra secondo gradiente. Se il Na⁺ interno aumenta, il gradiente cala, esce meno Ca²⁺ e la forza di contrazione cresce. L'esempio della digossina non è nelle sbobine (Lehninger).")

q('u1205-148', C, 'f', L(4), "Secondo la lezione, quali recettori avviano la cascata che porta all'IP₃ e al rilascio di Ca²⁺ dal reticolo?", [
  'Recettori intracellulari per gli ormoni steroidei e tiroidei',
  'Recettori serin/treonin-chinasici per TGF-β e BMP',
  'Recettori guanilato ciclasici per il fattore natriuretico atriale',
  'Recettori tirosin-chinasici e recettori accoppiati a proteine G',
  "Recettori canale per l'acetilcolina della placca motrice",
  ], 3,
  'La lezione indica che sia i recettori a 7 eliche (via Gq e PLCβ) sia i recettori tirosin-chinasici (via PLCγ) portano alla formazione di IP₃, che apre il suo recettore canale sul reticolo e fa uscire Ca²⁺ nel citosol.')

"""Giro 2026-12-03, blocco 2 – Biologia molecolare: argomenti meno coperti (recettori serin/treonin-
chinasici e terapia, spegnimento del segnale, calmodulina, ANP, sistema renina-angiotensina-aldosterone,
gusto, olfatto, vitamina D3, folato, SCID, timidilato sintasi e chemioterapici, degradazione delle
pirimidine, cellule del ferro, epcidina), da lezioni e appunti 2023/24."""
from bank_common import q as _q

S = "Biologia molecolare"


def q(*a, **k):
    k.setdefault("src", S)
    _q(*a, **k)


def A(p):
    return f"appunti 2023/24, p. {p}"


def L(n):
    return f"lezione {n}"


# ── Recettori serin/treonin-chinasici ──────────────────────────────────────
C = "bm2-sertre"

q("u1203-101", C, "f", A(21), "A che cosa contribuiscono, secondo gli appunti, le mutazioni dei recettori serin/treonin-chinasici?", [
  "All'immunodeficienza combinata grave, per difetto delle chinasi Jak",
  "All'emocromatosi ereditaria, per eccesso di assorbimento del ferro",
  "Al diabete di tipo 2, per perdita di risposta all'insulina nel muscolo",
  "All'ipertensione, per aumento della secrezione di aldosterone",
  "All'insorgenza, allo sviluppo e all'aggravamento di alcuni tumori",
  ], 4,
  "I recettori per TGF-β e BMP controllano crescita e differenziamento: le loro mutazioni contribuiscono all'insorgenza, allo sviluppo e all'aggravamento di alcune forme di cancro.")

q("u1203-102", C, "h", L(2), "Che cosa distingue la via del TGF-β dalla via Jak-Stat delle citochine?", [
  "Nel TGF-β i fattori nucleari sono STAT; nelle citochine sono le Smad fosforilate",
  "Nel TGF-β agisce una proteina G trimerica; nelle citochine agisce Ras con Raf",
  "Nel TGF-β il recettore fosforila tirosine; nelle citochine fosforila serine e treonine",
  "Nel TGF-β è chinasi il recettore stesso; nelle citochine la chinasi è Jak, associata",
  "Nel TGF-β il recettore è nel nucleo; nelle citochine sta sulla membrana plasmatica",
  ], 3,
  "Il recettore del TGF-β ha un dominio C-terminale catalitico (serin/treonin-chinasi) e attiva direttamente le Smad. Il recettore delle citochine non ha attività enzimatica: lega chinasi Jak, che fosforilano il recettore e richiamano STAT. In entrambi i casi un fattore di trascrizione fosforilato va nel nucleo.")

q("u1203-103", C, "m", L(2), "In che stato si trova il dominio catalitico di un recettore serin/treonin-chinasico in assenza di ligando?", [
  "Attivo a metà, e il ligando ne raddoppia la velocità massima",
  "Inattivo: diventa chinasi solo dopo il legame e la dimerizzazione",
  "Attivo, ma rivolto verso l'esterno della cellula sul lato N-terminale",
  "Attivo come fosfatasi, e il ligando lo converte in una chinasi",
  "Inattivo perché legato a una proteina Hsp, come i recettori steroidei",
  ], 1,
  "Per tutti i recettori catalitici la sbobina sottolinea che senza ligando non c'è attività enzimatica: il legame del fattore sul dominio N-terminale extracellulare induce dimerizzazione e fosforilazione, e solo allora il dominio C-terminale citosolico agisce. Le Hsp riguardano i recettori steroidei.")

# ── Recettori come bersaglio terapeutico ───────────────────────────────────
C = "bm2-terapia"

q("u1203-104", C, "h", A(20), "In un tumore il recettore HER1 è così iperespresso da dimerizzare anche senza ligando. Quale strategia è più razionale?", [
  "Un farmaco che lega il fattore di crescita in circolo e lo sottrae al recettore",
  "Un farmaco che aumenta la sintesi del fattore di crescita per desensibilizzare il recettore",
  "Un farmaco che inibisce l'adenilato ciclasi, a valle del recettore iperespresso",
  "Un anticorpo monoclonale che lega il recettore stesso, come il cetuximab",
  "Un farmaco che blocca la β-arrestina per impedire l'internalizzazione del recettore",
  ], 3,
  "Se l'ipersintesi del recettore lo fa dimerizzare in assenza di fattore di crescita, sottrarre il ligando non serve: bisogna colpire il recettore (anticorpo monoclonale anti-HER1 o molecola anti-recettore). L'adenilato ciclasi non fa parte della via di Ras.")

q("u1203-105", C, "h", L(2), "Un carcinoma con HER2 iperespresso porta anche una mutazione oncogenica di Raf. Perché il trastuzumab potrebbe dare scarso beneficio?", [
  "Perché Raf mutato fosforila HER2 sul dominio extracellulare e ne impedisce il legame con l'anticorpo",
  "Perché Raf mutato aumenta la sintesi di HER2 a tal punto da saturare l'anticorpo in circolo",
  "Perché Raf mutato attiva MEK anche senza Ras: il segnale riparte a valle del recettore bloccato",
  "Perché Raf mutato trasforma HER2 in un recettore serin/treonin-chinasico non riconosciuto",
  "Perché Raf mutato degrada l'anticorpo prima che raggiunga la membrana della cellula tumorale",
  ], 2,
  "La sbobina descrive che una mutazione oncogenica di Raf ripristina la segnalazione anche con Ras bloccato (N17Ras): MEK è a valle di Ras e Raf. Bloccare HER2 a monte non spegne una via già accesa più in basso (il concetto di resistenza non è nelle sbobine, ma segue dalla gerarchia della via).")

q("u1203-107", C, "a", L(2), "Perché gli anticorpi monoclonali contro i recettori HER possono colpire in modo selettivo le cellule tumorali?", [
  "Perché le cellule sane non esprimono alcun recettore della famiglia HER",
  "Perché gli anticorpi entrano solo nelle cellule che si dividono attivamente",
  "Perché nelle cellule sane i recettori HER restano chiusi nel reticolo endoplasmatico",
  "Perché bersagliano recettori attivati in modo anomalo durante la trasformazione",
  "Perché gli anticorpi sono attivati solo dal pH acido dell'ambiente tumorale",
  ], 3,
  "La sbobina parla di anticorpi selettivi per recettori «attivati in maniera anomala durante la trasformazione delle cellule». I recettori HER sono espressi anche in diversi tipi cellulari sani, ma nei tumori sono mutati o iperespressi.")

# ── Spegnimento e desensibilizzazione ──────────────────────────────────────
C = "bm3-spegnimento"

q("u1203-110", C, "h", L(3), "In una cellula con un analogo non idrolizzabile del GTP, il recettore β-adrenergico lega la β-arrestina. Che cosa ci si aspetta?", [
  "Le Gα già caricate restano attive: la β-arrestina impedisce solo nuove attivazioni",
  "Le Gα già caricate si spengono subito, perché la β-arrestina ne stimola la GTPasi",
  "Le Gα già caricate tornano al recettore e vengono internalizzate insieme a esso",
  "Le Gα già caricate si riassociano a βγ, perché l'analogo ha affinità alta per il trimero",
  "Le Gα già caricate vengono defosforilate da una fosfatasi richiamata dalla PKA",
  ], 0,
  "La β-arrestina occupa la superficie del recettore che serve a legare la proteina G: blocca nuove attivazioni, ma lo spegnimento della Gα già attivata dipende dalla sua attività GTPasica. Con un GTP non idrolizzabile (come quello usato per cristallizzare Ras) la Gα resta legata al nucleotide e attiva.")

# ── Calmodulina ────────────────────────────────────────────────────────────
C = "bm4-calmodulina"

q("u1203-111", C, "l", A(33), "Com'è organizzata la struttura della calmodulina?", [
  "Quattro subunità identiche, ognuna con un sito per il Ca²⁺ a mano EF",
  "Un'unica catena a foglietto β, con quattro anse ricche di istidine che legano il Ca²⁺",
  "Due catene unite da un ponte disolfuro, ciascuna con un unico sito per il Ca²⁺",
  "Un dimero di subunità α e β, con il Ca²⁺ legato all'interfaccia tra le due",
  "Un'unica catena: una lunga α-elica separa due domini a mano EF, con 2 Ca²⁺ ciascuno",
  ], 4,
  "La calmodulina è una sola catena polipeptidica: una lunga α-elica centrale separa due domini a mano EF; nei loop di ciascun dominio sono coordinati due Ca²⁺, per un totale di quattro.")

q("u1203-112", C, "m", L(4), "Perché la Ca²⁺-calmodulina può influenzare anche la via del cAMP?", [
  "Perché il Ca²⁺ legato alla calmodulina viene trasformato in cAMP dall'adenilato ciclasi",
  "Perché la calmodulina fosforila la subunità regolatrice della PKA e la stacca",
  "Perché la calmodulina modula sia l'adenilato ciclasi sia le fosfodiesterasi",
  "Perché la calmodulina è la subunità βγ della proteina Gs nelle cellule muscolari",
  "Perché la calmodulina lega il cAMP al posto del Ca²⁺ quando il Ca²⁺ è basso",
  ], 2,
  "Tra gli enzimi modulati dalla Ca²⁺-calmodulina la sbobina cita l'adenilato ciclasi e le fosfodiesterasi dei nucleotidi ciclici: così il Ca²⁺ controlla sia la formazione sia la degradazione del cAMP.")

q("u1203-113", C, "h", L(4), "Su una cellula muscolare liscia si applica un inibitore della calmodulina. Quale effetto è coerente con la sbobina?", [
  "Più contrazione, perché la calmodulina libera attiva la fosfatasi della miosina",
  "Nessun effetto, perché nel muscolo liscio il Ca²⁺ agisce solo tramite troponina",
  "Più glicogenosintesi e meno contrazione, per attivazione della fosforilasi chinasi",
  "Meno contrazione: non si attiva la chinasi delle catene leggere della miosina",
  "Più rilascio di Ca²⁺, perché la calmodulina chiude i recettori della rianodina",
  ], 3,
  "Nella muscolatura liscia la Ca²⁺-calmodulina attiva la chinasi delle catene leggere della miosina, che permette la contrazione. Bloccando la calmodulina il Ca²⁺ non attiva la chinasi. La calmodulina favorisce la riapertura dei recettori della rianodina, non la chiusura; la fosforilasi chinasi attivata degrada il glicogeno.")

q("u1203-114", C, "f", L(4), "Quando la calmodulina inizia a legare il Ca²⁺?", [
  "Quando la PKA fosforila la calmodulina e ne apre i siti di legame",
  "Quando sale il Ca²⁺ citosolico, aperti i canali per l'IP₃",
  "Quando il Ca²⁺ citosolico scende sotto 10⁻⁸ M, a riposo",
  "Quando il DAG la porta sulla membrana insieme alla PKC",
  "Quando il Ca²⁺ viene pompato nel reticolo dalla Ca²⁺-ATPasi",
  ], 1,
  "A riposo il Ca²⁺ citosolico è circa 10⁻⁷–10⁻⁸ M. Quando si aprono i canali per l'IP₃ del reticolo il Ca²⁺ citosolico sale e viene coordinato dai domini a mano EF della calmodulina, che cambia conformazione.")

# ── Peptide natriuretico atriale ───────────────────────────────────────────
C = "bm6-anp"

q("u1203-115", C, "f", A(50), "Rispetto alla vasopressina, che effetto ha l'ANP sull'eliminazione di acqua?", [
  "La riduce, perché aumenta le acquaporine nel tubulo",
  "La aumenta, perché si oppone alla vasopressina",
  "Non la modifica, perché agisce solo sul cuore",
  "La riduce, perché stimola la secrezione di renina",
  "La aumenta, perché ne potenzia l'azione sul rene",
  ], 1,
  "L'ANP aumenta la filtrazione glomerulare e l'escrezione di acqua, riduce il riassorbimento di Na⁺ e inibisce la renina: i fattori natriuretici antagonizzano l'azione della vasopressina.")

q("u1203-116", C, "h", L(6), "Per quali due vie l'ANP riduce l'aldosterone?", [
  "Stimola l'ACE nel polmone e attiva la PKC delle cellule della corticale",
  "Inibisce l'aminopeptidasi e blocca l'ingresso dell'aldosterone nel tubulo",
  "Lega il recettore dell'aldosterone e aumenta la sintesi di vasopressina",
  "Riduce la renina e, col cGMP, blocca sintesi e secrezione di aldosterone",
  "Degrada l'angiotensinogeno e attiva una fosfodiesterasi del cAMP surrenale",
  ], 3,
  "L'ANP inibisce la secrezione di renina, quindi si forma meno angiotensina II/III; inoltre il cGMP prodotto dal suo recettore guanilato ciclasi antagonizza la PKC attivata dall'angiotensina e blocca sintesi e secrezione dell'aldosterone.")

q("u1203-117", C, "a", L(6), "Quale confronto tra vasopressina e ANP sul rene è corretto?", [
  "Vasopressina: recettore guanilato ciclasi e PKG. ANP: recettore a 7 eliche, Gs, cAMP e PKA",
  "Vasopressina: recettore a 7 eliche, Gs, cAMP e PKA. ANP: recettore guanilato ciclasi e PKG",
  "Vasopressina: recettore nucleare e sintesi di canali. ANP: recettore a 7 eliche e PLC",
  "Vasopressina: recettore tirosin-chinasico e Ras. ANP: guanilato ciclasi citosolica a eme",
  "Vasopressina: recettore a 7 eliche e PLC. ANP: recettore nucleare con dita di zinco Cys4",
  ], 1,
  "La vasopressina lega nei tubuli distali un recettore a 7 eliche accoppiato a Gs: cAMP, PKA ancorata da AKAP e acquaporine. L'ANP lega un recettore transmembrana con attività guanilato ciclasi: cGMP e PKG. La guanilato ciclasi a eme, citosolica, è quella dell'NO.")

q("u1203-118", C, "l", A(50), "Nello schema degli appunti sui recettori guanilato ciclasi, quale abbinamento ligando – recettore è corretto?", [
  "ANP – GC-B; BNP e CNP – GC-A",
  "ANP e CNP – GC-A; BNP – GC-B",
  "ANP, BNP e CNP – solo GC-A",
  "ANP e BNP – sGC; CNP – GC-A",
  "ANP e BNP – GC-A; CNP – GC-B",
  ], 4,
  "Lo schema mostra ANP e BNP sulla guanilato ciclasi di membrana GC-A e CNP sulla GC-B; la sGC (solubile) è quella attivata dall'NO prodotto dalla NOS. Il testo degli appunti parla solo dell'ANP.")

# ── Sistema renina-angiotensina-aldosterone ────────────────────────────────
C = "bm6-raa"

q("u1203-119", C, "f", A(53), "Da quale ghiandola viene secreto l'aldosterone?", [
  "Dalla midollare del surrene",
  "Dalla neuroipofisi",
  "Dalla corticale del surrene",
  "Dall'apparato iuxtaglomerulare",
  "Dai miociti dell'atrio",
  ], 2,
  "L'aldosterone è un mineralcorticoide steroideo secreto dalla corticale del surrene (zona glomerulare, nello schema) quando servono più Na⁺ e più pressione. La midollare secerne adrenalina, la neuroipofisi rilascia vasopressina, l'atrio l'ANP.")

q("u1203-120", C, "m", L(6), "Oltre ai canali del Na⁺, quale altro gene viene attivato dall'aldosterone nella cellula del tubulo?", [
  "Quello di un recettore a 7 eliche per l'angiotensina II, sulla membrana apicale",
  "Quello dell'acquaporina 2, che viene portata in membrana da vescicole",
  "Quello di uno scambiatore Na⁺/K⁺ della membrana basolaterale",
  "Quello della renina, che viene secreta dalla stessa cellula del tubulo",
  "Quello di una guanilato ciclasi di membrana sensibile all'ANP",
  ], 2,
  "Il complesso aldosterone-recettore aumenta l'espressione dei canali del Na⁺ e di uno «scambiatore Na/K» basolaterale, cioè la Na⁺/K⁺-ATPasi (la sbobina la chiama scambiatore: semplificazione accettabile). Le acquaporine sono regolate dalla vasopressina.")

q("u1203-121", C, "h", L(6), "Un paziente iperteso assume un ACE-inibitore. Che cosa ci si aspetta?", [
  "Angiotensina I bassa, angiotensina II alta e aldosterone aumentato",
  "Angiotensina I alta, angiotensina II bassa e aldosterone ridotto",
  "Angiotensina I alta, angiotensina II alta e aldosterone invariato",
  "Angiotensina I bassa, angiotensina II bassa e renina anch'essa ridotta",
  "Angiotensina I invariata, angiotensina III alta e aldosterone aumentato",
  ], 1,
  "L'ACE converte l'angiotensina I in angiotensina II; bloccandolo l'angiotensina I si accumula, si formano meno angiotensina II e III e quindi meno aldosterone. Gli ACE-inibitori come antipertensivi sono citati in Biochimica II (p. 303); l'effetto sui singoli peptidi non è esplicitato nelle sbobine.")

q("u1203-122", C, "a", A(53), "Come agisce l'ACE sull'angiotensina I per formare l'angiotensina II?", [
  "Toglie l'Asp N-terminale, come un'aminopeptidasi",
  "Taglia l'angiotensinogeno a monte di due leucine",
  "Toglie un dipeptide C-terminale: da 10 a 8 residui",
  "Aggiunge due residui C-terminali: da 8 a 10 residui",
  "Toglie un tripeptide N-terminale: da 10 a 7 residui",
  ], 2,
  "L'angiotensina I è un decapeptide; l'ACE è una dipeptidil-carbossipeptidasi che stacca il dipeptide C-terminale (His-Leu) e dà l'ottapeptide angiotensina II, Asp…Phe (non è nelle sbobine, Lehninger). L'aminopeptidasi che toglie l'Asp N-terminale forma l'angiotensina III.",
  note="Appunti 2023/24, p. 53 (e lezione 6): l'enzima di conversione è chiamato «ACE2» e l'angiotensina II è descritta come un peptide «dall'Asp alla Pro (7 aa)». L'enzima è l'ACE (l'ACE2 degrada l'angiotensina II) e l'angiotensina II è un ottapeptide che termina con Phe (Lehninger).")

# ── Gusto ──────────────────────────────────────────────────────────────────
C = "bm7-gusto"

q("u1203-123", C, "h", L(7), "Nella percezione del dolce la PKA chiude i canali del K⁺. Perché questo depolarizza la cellula del gusto?", [
  "Perché il K⁺ non può più entrare, e manca la sua carica positiva dentro la cellula",
  "Perché il K⁺ non può più uscire, e le cariche positive restano dentro la cellula",
  "Perché il K⁺ trattenuto fuori dalla cellula richiama Cl⁻ dall'interno della cellula",
  "Perché i canali chiusi diventano permeabili al Na⁺, che entra secondo gradiente",
  "Perché il K⁺ viene pompato nel reticolo e libera Ca²⁺ nel citosol della cellula",
  ], 1,
  "Il K⁺ è più concentrato dentro la cellula e a riposo esce dai canali aperti, mantenendo il potenziale negativo. Chiudendo i canali l'efflusso di K⁺ si riduce, le cariche positive restano dentro e la membrana si depolarizza.",
  note="Sbobina di Biologia molecolare, lezione 7: c'è scritto che la chiusura dei canali «riduce l'ingresso di K nella cellula». Il K⁺ esce dalla cellula secondo gradiente: la chiusura ne riduce l'uscita (Lehninger).")

q("u1203-124", C, "a", A(60), "Che cosa hanno in comune la via del dolce (zucchero) e quella dei dolcificanti artificiali?", [
  "Entrambe aprono canali del Cl⁻ attivati dal Ca²⁺, come avviene nei neuroni olfattivi",
  "Entrambe usano la Gα della gustducina per attivare l'adenilato ciclasi nella membrana apicale",
  "Entrambe aprono canali cationici controllati dal cGMP, come nei bastoncelli della retina",
  "Entrambe passano per le βγ della gustducina, che attivano la fosfolipasi C e liberano IP₃",
  "Entrambe chiudono canali del K⁺ fosforilandoli, con la PKA nella prima e la PKC nella seconda",
  ], 4,
  "Con lo zucchero la Gα-gustducina attiva l'adenilato ciclasi e la PKA fosforila e chiude i canali del K⁺ basolaterali; con il dolcificante le βγ attivano la PLC e la PKC, che chiude gli stessi canali (e apre canali del Ca²⁺ che rinforzano la depolarizzazione).")

q("u1203-125", C, "f", A(59), "Dove viene espressa la gustducina?", [
  "Nei neuroni olfattivi, insieme ai recettori guanilato ciclasi",
  "Nei bastoncelli della retina, insieme alla rodopsina",
  "In tutte le cellule epiteliali della mucosa della bocca",
  "Nelle taste receptor cells, insieme ai recettori a 7 eliche",
  "Nei miociti dell'atrio, insieme ai recettori per l'ANP",
  ], 3,
  "La gustducina è la proteina G del gusto: è espressa in modo selettivo nelle taste receptor cells, cellule epiteliali specializzate con proprietà neuronali, insieme ai recettori a 7 eliche. Nella retina la proteina G è la transducina.")

# ── Olfatto ────────────────────────────────────────────────────────────────
C = "bm7-olfatto"

q("u1203-126", C, "f", A(59), "In quale parte del neurone olfattivo avviene il legame della molecola odorosa?", [
  "Sull'assone, vicino alla sinapsi con il bulbo olfattivo",
  "Sulle cellule di supporto, che poi passano il segnale al neurone",
  "Sulle ciglia, dove arriva libera o con proteine di legame",
  "Nel nucleo, dove si lega a un recettore intracellulare",
  "Sulla lamina basale, dove si trovano i recettori a 7 eliche",
  ], 2,
  "I neuroni olfattivi hanno ciglia modificate: lì la molecola odorosa, libera o accompagnata da proteine di legame dello strato mucoso, raggiunge il suo recettore a 7 eliche accoppiato a proteina G.")

q("u1203-127", C, "l", A(59), "Come si chiama, nello schema degli appunti, la proteina G attivata dai recettori olfattivi?", [
  "Gustducina, come nel gusto",
  "Transducina, come nella retina",
  "Gq, che attiva la fosfolipasi C",
  "Ras, che attiva Raf e le MAP chinasi",
  "Golf, che attiva l'adenilato ciclasi",
  ], 4,
  "Nello schema la Gα-GTP olfattiva è indicata come Golf: attiva l'adenilato ciclasi e fa salire il cAMP. La gustducina è del gusto, la transducina della retina.")

q("u1203-128", C, "h", A(59), "Un farmaco blocca i canali cationici controllati dal cAMP del neurone olfattivo. Che cosa succede quando arriva una molecola odorosa?", [
  "Il cAMP sale ma non entra Ca²⁺: i canali del Cl⁻ restano chiusi e la depolarizzazione manca",
  "Il cAMP non sale, perché il blocco dei canali inibisce a monte l'adenilato ciclasi olfattiva",
  "Il cAMP sale e i canali del Cl⁻ si aprono lo stesso, perché sono attivati dal cAMP stesso",
  "Il cAMP sale e la depolarizzazione aumenta, perché il Ca²⁺ non chiude più i suoi canali",
  "Il cAMP sale e si attiva la PKA, che apre i canali del K⁺ e depolarizza la cellula",
  ], 0,
  "La sequenza è: Golf → adenilato ciclasi → cAMP → apertura dei canali cationici cAMP-dipendenti → ingresso di Ca²⁺ → apertura dei canali del Cl⁻ → uscita di Cl⁻ e depolarizzazione. Senza ingresso di Ca²⁺ si perde anche la corrente di Cl⁻ che amplifica il segnale.")

q("u1203-129", C, "m", A(59), "Oltre al Ca²⁺ che richiude i canali, quali meccanismi spengono il segnale olfattivo nello schema degli appunti?", [
  "Una fosfatasi che toglie i fosfati alla Golf e un'arrestina che lega la molecola odorosa",
  "Una fosfodiesterasi che idrolizza il cAMP e una chinasi che fosforila il recettore",
  "Una guanilato ciclasi che consuma GTP e una lipasi che degrada la molecola odorosa",
  "Una fosfolipasi C che consuma PIP₂ e una pompa che espelle il Ca²⁺ entrato",
  "Una proteasi che taglia il recettore e una deaminasi che inattiva il cAMP",
  ], 1,
  "Nello schema: la Golf idrolizza il GTP e si spegne, una fosfodiesterasi idrolizza il cAMP, una chinasi del recettore lo fosforila e lo inattiva, e il Ca²⁺ riduce l'affinità dei canali per il cAMP; la molecola odorosa viene rimossa per metabolismo.")

# ── Vitamina D3 e VDR ──────────────────────────────────────────────────────
C = "bm7-vitd"

q("u1203-130", C, "m", L(7), "Che cosa fa il recettore della vitamina D3 in assenza del suo ligando?", [
  "Lega già il DNA e attiva al massimo la trascrizione",
  "Resta sulla membrana come canale per il Ca²⁺",
  "Attiva la PKC e il diacilglicerolo nel citosol",
  "Viene degradato subito nel proteasoma citosolico",
  "Si trova nel nucleo ma non riconosce il DNA",
  ], 4,
  "Il VDR si trova nel nucleo ma non riconosce il DNA senza vitamina D3; quando la lega riconosce gli elementi di risposta e controlla geni come quelli delle ATPasi Ca²⁺-dipendenti.")

q("u1203-131", C, "l", L(7), "Che cosa riconosce sul DNA il complesso vitamina D3 – recettore?", [
  "Il CRE, l'elemento di risposta al cAMP legato da CREB",
  "Il VDRE, l'elemento di risposta alla vitamina D3",
  "Il GRE, l'elemento di risposta ai glucocorticoidi",
  "L'IRE, l'elemento di risposta al ferro sull'mRNA",
  "Il RARE, l'elemento di risposta all'acido retinoico",
  ], 1,
  "Il recettore (VDR) riconosce sequenze consenso chiamate elementi di risposta alla vitamina D3 (VDRE, o VD3RE nella lezione 6), con dita di zinco Cys4.",
  note="Sbobina di Biologia molecolare, lezione 7, e appunti 2023/24, p. 54: c'è scritto che il recettore «riconosce il VDR3, cioè la vitamina D3 responsive elements». VDR è il recettore; l'elemento di risposta sul DNA è il VDRE (Lehninger).")

q("u1203-132", C, "a", A(54), "Quale osservazione fa pensare che gli effetti non genomici degli steroidi non passino per il recettore nucleare classico?", [
  "Richiedono ore, perché dipendono dalla sintesi di nuove proteine",
  "Non sempre sono bloccati dagli antagonisti classici dei recettori",
  "Avvengono solo nelle cellule che non hanno alcun recettore nucleare",
  "Sono bloccati da inibitori della trascrizione come l'actinomicina",
  "Compaiono solo con la vitamina D3 e mai con gli altri steroidi",
  ], 1,
  "Gli effetti non genomici sono rapidi (minuti), partono dalla membrana e sembrano mediati da recettori nucleari localizzati in membrana o da recettori di membrana specifici; non sempre sono bloccati dagli antagonisti classici. Riguardano molti steroidi (aldosterone, estradiolo, progesterone, glucocorticoidi, androgeni).",
  note="Sbobina di Biologia molecolare, lezione 7, e appunti 2023/24, p. 54: c'è scritto che gli effetti non genomici «non sempre sono bloccati dai classici agonisti dei recettori». Si intendono gli antagonisti: un agonista non blocca il recettore.")

# ── Acido folico e THF ─────────────────────────────────────────────────────
C = "bm8-folato"

q("u1203-133", C, "f", A(66), "Su quali atomi del tetraidrofolato vengono legate le unità monocarboniose?", [
  "N1 e N3",
  "C6 e C9",
  "N5 e N10",
  "N8 e C7",
  "C4a e N8",
  ], 2,
  "Le posizioni dove si legano le unità monocarboniose sono N5 (sull'anello pteridinico) e N10 (l'azoto del p-amminobenzoato), da sole o a ponte (N5,N10).")

q("u1203-134", C, "l", A(66), "Come si chiama la molecola formata da pterina e p-amminobenzoato, prima dell'aggiunta del glutammato?", [
  "Acido folinico",
  "Diidrobiopterina",
  "Acido orotico",
  "Acido pteroilglutammico",
  "Acido pteroico",
  ], 4,
  "2-ammino-4-ossi-6-metilpterina + PABA = acido pteroico; acido pteroico + glutammato (legame ammidico) = acido folico, cioè acido pteroilglutammico.")

q("u1203-135", C, "m", L(8), "Come si passa dal folato al tetraidrofolato?", [
  "Con due riduzioni successive della DHF reduttasi, con NADPH, passando per il DHF",
  "Con una sola riduzione della metilen-THF reduttasi, che usa FADH₂ e forma metil-THF",
  "Con due ossidazioni della metilen-THF deidrogenasi, con NADP⁺, passando per il metenile",
  "Con l'aggiunta di glutammati dalla folil-poliglutammato sintetasi, che consuma ATP",
  "Con una riduzione della diidrobiopterina reduttasi, che usa NADH come la tirosina idrossilasi",
  ], 0,
  "La diidrofolato reduttasi agisce due volte con NADPH: folato → diidrofolato → tetraidrofolato. La poliglutammazione trattiene il folato nella cellula ma non lo riduce.")

q("u1203-136", C, "a", A(66), "Da quali parti della molecola provengono N5 e N10 del tetraidrofolato?", [
  "Entrambi dall'anello pteridinico, uno per ciascun anello",
  "N5 dal glutammato e N10 dall'anello pteridinico",
  "N5 dall'anello pteridinico e N10 dall'azoto del PABA",
  "N5 dall'azoto del PABA e N10 dal primo glutammato",
  "Entrambi dal PABA, che porta due gruppi amminici",
  ], 2,
  "N5 fa parte dell'anello pteridinico; N10 è l'azoto amminico del p-amminobenzoato, legato al metilene (C9) della pterina. Per questo l'unità a ponte N5,N10 collega la pterina al PABA.")

# ── SCID ───────────────────────────────────────────────────────────────────
C = "bm9-scid"

q("u1203-137", C, "m", A(79), "Quale effetto collaterale a lungo termine ha la terapia enzimatica sostitutiva con adenosina deaminasi?", [
  "L'accumulo di inosina, che precipita nel rene come fa l'acido urico",
  "Lo sviluppo di anticorpi che neutralizzano l'enzima somministrato",
  "L'inserzione del gene in un punto non controllato del genoma",
  "La comparsa di linfociti del donatore che attaccano il paziente",
  "L'inibizione della ribonucleotide reduttasi da parte dell'enzima",
  ], 1,
  "Le iniezioni a vita dell'enzima correggono il difetto (sopravvivenza aumentata del 70% negli studi citati), ma a lungo termine il paziente può sviluppare anticorpi neutralizzanti: per questo l'enzima viene dato coniugato al PEG. L'inserzione casuale riguarda la terapia genica.")

q("u1203-138", C, "a", L(10), "Come si esegue la terapia genica «classica» della SCID descritta nella lezione?", [
  "Si inietta in vena un plasmide nudo, che entra solo nei linfociti",
  "Si somministra l'mRNA dell'enzima, che viene tradotto nel fegato",
  "Si trasfettano cellule del paziente con un retrovirus che si integra",
  "Si trapiantano cellule di un donatore compatibile, che producono l'enzima",
  "Si correggono in vivo le cellule staminali con proteine ricombinanti",
  ], 2,
  "Si prelevano cellule del paziente e si trasfettano con un vettore retrovirale che porta il gene dell'adenosina deaminasi funzionante; il genoma virale si integra stabilmente e il gene viene trascritto. I limiti: basso attecchimento, bassa trascrizione e inserzione non controllata.")

q("u1203-139", C, "f", A(79), "Quale approccio di terapia genica per la SCID si sta sperimentando attualmente, secondo le sbobine?", [
  "L'editing genomico con CRISPR-Cas9",
  "Gli oligonucleotidi antisenso",
  "L'RNA interference con siRNA",
  "I vettori adenovirali non integranti",
  "I liposomi con l'enzima purificato",
  ], 0,
  "Dopo terapia enzimatica (PEG-ADA), trapianto di midollo e terapia genica con retrovirus, le sbobine citano l'approccio basato su CRISPR-Cas9, usato per diverse malattie genetiche.")

# ── Timidilato sintasi e chemioterapici ────────────────────────────────────
C = "bm10-timidilato"

q("u1203-140", C, "m", L(10), "Quale analogo del folato citato nella lezione inibisce, come il 5-fluorouracile, la timidilato sintasi?", [
  "Il composto DDATHF",
  "Il composto ICI",
  "L'azaserina",
  "La tiazofurina",
  "L'idrossiurea",
  ], 1,
  "L'ICI è un analogo del folato che inibisce la timidilato sintasi; il DDATHF inibisce la GART, l'azaserina è un antagonista della glutammina, la tiazofurina dà un analogo del NAD che blocca l'IMP deidrogenasi, l'idrossiurea blocca la ribonucleotide reduttasi.")

q("u1203-141", C, "a", A("86–87"), "Oltre a inibire la timidilato sintasi, in che altro modo il 5-fluorouracile danneggia la cellula?", [
  "Viene incorporato negli RNA: blocca la maturazione degli rRNA e altera lo splicing",
  "Viene incorporato nelle proteine al posto della fenilalanina e ne altera il folding",
  "Inibisce la DHF reduttasi e impedisce la riduzione del folato introdotto con la dieta",
  "Si lega alla xantina ossidasi e fa accumulare ipoxantina tossica nella cellula",
  "Blocca la PRPP amidotransferasi e quindi la sintesi de novo delle purine",
  ], 0,
  "Il 5-FU trasferito sul PRPP dà un nucleotide che, fosforilato a trifosfato, entra negli RNA: inibisce la maturazione dei precursori degli rRNA 18S e 28S e altera lo splicing degli mRNA. In più, come fluorodeossiUMP, inibisce la timidilato sintasi.",
  note="Appunti 2023/24, p. 86–87 (e lezione 10): la fosforibosiltransferasi trasferirebbe il 5-FU sul PRPP formando direttamente il «5'-fluorodeossiUMP», che poi va negli RNA. Si forma prima il ribonucleotide FUMP (→ FUTP, incorporato nell'RNA); il FdUMP che inibisce la timidilato sintasi deriva dalla riduzione del ribonucleotide (Lehninger). Inoltre il fluoro è in posizione 5 della base, non 5'.")

q("u1203-142", C, "h", A(88), "Cellule tumorali con un difetto del trasportatore del folato diventano resistenti al metotrexato. Perché?", [
  "Perché senza folato la DHF reduttasi non viene più sintetizzata e il farmaco non ha bersaglio",
  "Perché il metotrexato entra con lo stesso trasportatore: arriva meno farmaco al bersaglio",
  "Perché il folato non entrato si accumula fuori dalla cellula e lega il metotrexato in circolo",
  "Perché il trasportatore difettoso pompa fuori dalla cellula il metotrexato già poliglutammato",
  "Perché senza folato la cellula smette di dividersi e i farmaci antiproliferativi non agiscono",
  ], 1,
  "Il metotrexato entra nella cellula attraverso i trasportatori del folato: un loro difetto riduce l'ingresso del farmaco. Gli altri meccanismi citati sono l'amplificazione del gene della DHF reduttasi, la DHF reduttasi mutata e i bassi livelli di folil-poliglutammato sintetasi.")

q("u1203-143", C, "m", L(10), "Quali reazioni blocca il metotrexato inibendo la DHF reduttasi?", [
  "Solo la riduzione del DHF prodotto dalla timidilato sintasi, non quella del folato",
  "La riduzione del folato introdotto e quella del DHF della timidilato sintasi",
  "La metilazione del dUMP, perché si lega al posto del dUMP nel sito attivo",
  "Solo la riduzione del folato introdotto con la dieta, non quella del DHF",
  "La riduzione dei ribonucleotidi a deossiribonucleotidi, insieme alla tioredossina",
  ], 1,
  "Il folato che entra va ridotto a DHF e poi a THF, e il DHF che si forma nella reazione della timidilato sintasi va riportato a THF: la DHF reduttasi fa entrambe le cose, e il metotrexato le blocca tutte e due. Il dUMP è il bersaglio del FdUMP, non del metotrexato.")

q("u1203-144", C, "f", A(87), "Oltre che nei tumori, in quale ambito si usano gli analoghi del folato come il metotrexato?", [
  "Come anticoagulanti nelle trombosi venose",
  "Come antivirali nell'epatite C cronica",
  "Come immunosoppressori nell'autoimmunità",
  "Come ipoglicemizzanti nel diabete di tipo 2",
  "Come antipertensivi nell'insufficienza cardiaca",
  ], 2,
  "Gli analoghi del folato riducono i deossinucleotidi trifosfati e bloccano le cellule in proliferazione: si usano nei tumori e, come immunosoppressori, nelle malattie autoimmuni.")

# ── Degradazione delle pirimidine ──────────────────────────────────────────
C = "bm10-degradazione"

q("u1203-145", C, "m", L(10), "In che ordine si arriva dall'uridina monofosfato (UMP) all'apertura dell'anello pirimidinico?", [
  "Riduzione dell'anello, distacco del ribosio, distacco del fosfato, apertura",
  "Distacco del ribosio, distacco del fosfato, apertura, riduzione dell'anello",
  "Apertura dell'anello, riduzione, distacco del fosfato, distacco del ribosio",
  "Distacco del fosfato, distacco del ribosio, riduzione, apertura dell'anello",
  "Distacco del fosfato, apertura dell'anello, riduzione, distacco del ribosio",
  ], 3,
  "Prima si toglie il fosfato (uridina), poi lo zucchero (uracile libero); la diidropirimidina deidrogenasi (NADPH) riduce l'anello, che solo allora viene aperto per idrolisi dalla diidropirimidinasi. La riduzione è il passaggio che rende possibile l'apertura.",
  note="Sbobina di Biologia molecolare, lezione 10: c'è scritto che il fosfato viene staccato da «nucleotide fosforilasi» e lo zucchero da «glicosidasi o nucleosidasi». Il fosfato è tolto da nucleotidasi; le fosforilasi (es. uridina fosforilasi) staccano lo zucchero come ribosio 1-fosfato (Lehninger).")

q("u1203-146", C, "a", L(10), "Nell'ultima idrolisi della degradazione dell'uracile si liberano NH₄⁺ e CO₂. Da quale gruppo provengono?", [
  "Dal carbossile della β-alanina, che viene ossidato",
  "Dal gruppo carbammilico sull'azoto della β-alanina",
  "Dal ribosio, staccato prima dell'apertura dell'anello",
  "Dal NADPH usato per ridurre l'anello pirimidinico",
  "Dal gruppo metilico in posizione 5 dell'anello",
  ], 1,
  "L'apertura dell'anello dà un N-carbammil-β-amminoacido; la successiva idrolisi stacca il gruppo carbammilico (ureido) come NH₄⁺ e CO₂ e libera il β-amminoacido (β-alanina dall'uracile). Il metile in C5 c'è solo nella timina.")

# ── Cellule che rilasciano ferro ───────────────────────────────────────────
C = "bm11-cellule"

q("u1203-148", C, "a", L(11), "Quanto ferro rilasciano ogni giorno enterociti e macrofagi, secondo lo schema della lezione?", [
  "Enterociti 20–30 mg; macrofagi 1–2 mg",
  "Enterociti 1–2 mg; macrofagi 20–30 mg",
  "Enterociti 1–2 g; macrofagi 2,5 g",
  "Enterociti 4 mg; macrofagi 300 mg",
  "Enterociti 1–2 mg; macrofagi 1–2 mg",
  ], 1,
  "Gli enterociti rilasciano 1–2 mg di ferro al giorno (pari all'assorbimento con la dieta), i macrofagi 20–30 mg, riciclati dagli eritrociti invecchiati: la maggior parte del ferro plasmatico viene dal riciclo.")

q("u1203-150", C, "h", L(11), "Per abbassare il ferro plasmatico, perché bloccare la ferroportina dei macrofagi pesa più che bloccare quella degli enterociti?", [
  "Perché i macrofagi riciclano 20–30 mg di ferro al giorno, gli enterociti 1–2 mg",
  "Perché gli enterociti non hanno ferroportina e rilasciano il ferro con il DMT1",
  "Perché il ferro degli enterociti viaggia libero e non si lega alla transferrina",
  "Perché i macrofagi sono le sole cellule che sintetizzano la transferrina circolante",
  "Perché gli enterociti rilasciano il ferro come eme, che l'epcidina non controlla",
  ], 0,
  "Ogni giorno entrano solo 1–2 mg di ferro con la dieta, mentre i macrofagi rimettono in circolo 20–30 mg dalla lisi degli eritrociti. L'epcidina agisce su entrambi (e sugli epatociti), ma il flusso maggiore è quello del riciclo macrofagico: per questo nell'infiammazione il ferro sierico cala in fretta.")

q("u1203-151", C, "f", L(11), "Quale cellula viene indicata come la più sensibile ai depositi di ferro dell'organismo?", [
  "Il precursore eritroide",
  "L'enterocita duodenale",
  "Il macrofago splenico",
  "L'epatocita del fegato",
  "Il neutrofilo circolante",
  ], 3,
  "L'epatocita può acquisire il ferro da varie fonti (anche ferro non legato alla transferrina), lo conserva nella ferritina, lo rilascia con ferroportina e ceruloplasmina ed è la cellula più sensibile ai depositi di ferro.")

# ── Regolazione sistemica: epcidina ────────────────────────────────────────
C = "bm11-epcidina"

q("u1203-153", C, "h", A(103), "Un soggetto trascorre alcune settimane in alta quota, in ipossia. Che cosa ci si aspetta per epcidina e ferro?", [
  "Epcidina alta: ferroportina degradata, meno assorbimento e ferro trattenuto nei macrofagi",
  "Epcidina bassa: ferroportina attiva, più assorbimento e più rilascio dai macrofagi",
  "Epcidina alta: più transferrina sintetizzata e più ferro portato al midollo osseo",
  "Epcidina bassa: ferroportina degradata, ferro trattenuto negli enterociti duodenali",
  "Epcidina invariata: l'ipossia agisce solo sull'EPO e non sul metabolismo del ferro",
  ], 1,
  "Ipossia ed eritropoiesi stimolata inibiscono la sintesi di epcidina: la ferroportina resta in membrana, aumentano assorbimento intestinale e rilascio da macrofagi ed epatociti, e il midollo riceve più ferro per l'emoglobina.")

q("u1203-154", C, "a", A(103), "Perché nell'insufficienza renale cronica l'epcidina tende ad aumentare?", [
  "Perché la filtrazione glomerulare ridotta ne diminuisce l'eliminazione",
  "Perché il rene danneggiato produce più EPO, che stimola l'epcidina",
  "Perché la filtrazione glomerulare aumentata stimola il fegato a produrla",
  "Perché il rene danneggiato perde ferro con le urine e il fegato reagisce",
  "Perché l'ipossia renale stimola direttamente la sintesi epatica di epcidina",
  ], 0,
  "Nello schema degli appunti tra gli stimoli che aumentano l'epcidina c'è il calo della filtrazione glomerulare (↓GFR, insufficienza renale cronica, dialisi): il piccolo peptide viene eliminato meno dal rene (non è nelle sbobine, ma è la spiegazione corrente). L'EPO e l'ipossia invece la riducono.",
  note="Appunti 2023/24, p. 103 (e lezione 11): nell'elenco degli stimoli che aumentano l'epcidina c'è scritto «aumento della filtrazione glomerulare». Lo schema della stessa pagina indica ↓GFR (insufficienza renale cronica, dialisi): è la riduzione della filtrazione ad aumentare l'epcidina.")

q("u1203-155", C, "h", L(11), "Una mutazione rende la ferroportina insensibile all'epcidina. Quale quadro è più probabile?", [
  "Anemia sideropenica, perché il ferro resta intrappolato negli enterociti e nei macrofagi",
  "Ferro normale, perché la sintesi di epcidina aumenta e compensa il difetto",
  "Ferro plasmatico basso, perché la ferroportina mutata non esporta più il ferro",
  "Accumulo di eme libero nel citosol degli eritrociti, con fotosensibilità",
  "Sovraccarico di ferro, perché assorbimento e rilascio non si possono più frenare",
  ], 4,
  "Se l'epcidina non riesce a internalizzare e degradare la ferroportina, enterociti e macrofagi continuano a esportare ferro: aumentano saturazione della transferrina e depositi, come nell'emocromatosi da epcidina insufficiente (la mutazione della ferroportina non è nelle sbobine).")

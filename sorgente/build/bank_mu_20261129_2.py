"""Giro 2026-11-29, blocco 2 – Biochimica I pp. 121–167 (cinetica, meccanismi catalitici,
regolazione, coenzimi) e Biochimica II (pagine meno coperte)."""
from bank_common import q

BI, BII = "Biochimica I", "Biochimica II"

# ── Biochimica I: cinetica (p. 121–125) ────────────────────────────────────
C = "d6-cinetica"

q("u1129-101", C, "m", "123", "Se raddoppi la concentrazione dell'enzima, che cosa succede a Vmax e Km?", [
  "La Vmax raddoppia, la Km non cambia",
  "La Km raddoppia, la Vmax non cambia",
  "Raddoppiano sia la Vmax sia la Km",
  "Non cambiano né la Vmax né la Km",
  "La Vmax raddoppia e la Km si dimezza",
  ], 0,
  "La Vmax è k₂·[E]T, quindi è proporzionale all'enzima totale. La Km dipende solo dalle costanti di velocità (k₁, k₋₁, k₂), non da quanto enzima c'è.",
  src=BI)

q("u1129-102", C, "m", "121, 125", "Nello schema E + S ⇄ ES → E + P, quale costante corrisponde alla costante catalitica kcat?", [
  "k₂, che trasforma il complesso ES in E + P",
  "k₁, che forma il complesso ES da E + S",
  "k₋₁, che dissocia il complesso ES in E + S",
  "Il rapporto k₋₁/k₁, cioè la costante di dissociazione",
  "Il rapporto (k₋₁ + k₂)/k₁, cioè la Km",
  ], 0,
  "La kcat (numero di turnover) nello schema di Michaelis-Menten è k₂, la costante del passaggio ES → E + P. k₁ è di secondo ordine (dipende da [E] e [S]); k₋₁ e k₂ sono di primo ordine.",
  note="Sbobina di Biochimica I, p. 121: chiama k₁ «costante di formazione di prodotto» e k₂ «costante di decomposizione»; k₁ è la costante di formazione del complesso ES e k₂ quella di formazione del prodotto (kcat), come la sbobina stessa dice a p. 125.",
  src=BI)

# ── Biochimica I: meccanismi catalitici (p. 131–141) ───────────────────────
C = "d6-meccanismi"

q("u1129-103", C, "l", "131–132", "Quali residui formano la triade catalitica della chimotripsina?", [
  "Asp102, His57 e Ser195",
  "Asp57, His102 e Ser195",
  "Asp102, His195 e Ser57",
  "Glu35, Asp52 e Ser195",
  "Asp25, His57 e Ser221",
  ], 0,
  "Aspartato 102, istidina 57 e serina 195 sono lontani nella sequenza ma il ripiegamento li porta vicini nel sito attivo, uniti da legami a idrogeno. Glu35 e Asp52 sono del lisozima, Asp25 della proteasi dell'HIV, Ser221 della subtilisina.",
  src=BI)

q("u1129-104", C, "a", "131–132", "Da sola, la serina cederebbe il protone dell'ossidrile solo sopra pH 13. Perché nella chimotripsina la Ser195 lo cede a pH neutro?", [
  "L'His57, orientata e polarizzata dall'Asp102, si comporta da base forte e glielo strappa",
  "L'Asp102 strappa direttamente il protone alla serina e lo cede subito all'acqua del sito",
  "Il buco dell'ossianione abbassa il pK della serina legando a sé il suo ossigeno",
  "Il substrato protona l'istidina, che a sua volta spinge la serina a dissociarsi",
  "Lo ione zinco del sito attivo lega l'ossidrile della serina e ne libera il protone",
  ], 0,
  "Nel contesto del sito attivo l'istidina 57, tenuta in posizione dall'aspartato 102 (deprotonato, pK ≈ 4), diventa una base abbastanza forte da prendere il protone della serina, che diventa alcossido e attacca il carbonile. Il buco dell'ossianione stabilizza poi l'intermedio tetraedrico.",
  src=BI)

q("u1129-105", C, "m", "135–136", "Nelle serin proteasi di organismi diversi Asp, His e Ser stanno in punti diversi della sequenza. Come mai la triade funziona in tutte?", [
  "Il ripiegamento porta comunque i tre residui nella stessa disposizione nel sito attivo",
  "I tre residui vengono avvicinati da tagli proteolitici che accorciano la catena dello zimogeno",
  "In tutte queste proteasi i tre residui sono in realtà consecutivi nella sequenza",
  "La triade si forma tra subunità diverse che si associano a formare un dimero",
  "Ogni proteasi usa una triade di residui diversi, adatta al proprio substrato",
  ], 0,
  "La triade catalitica si è conservata nell'evoluzione: anche se i geni la codificano in posizioni diverse, il ripiegamento globale allinea aspartato, istidina e serina nello stesso modo nel sito attivo.",
  src=BI)

q("u1129-106", C, "f", "137", "Quale di questi enzimi è un'aspartil proteasi?", [
  "La renina",
  "La tripsina",
  "L'elastasi",
  "La subtilisina",
  "La chimotripsina",
  ], 0,
  "Pepsina, chimosina, catepsina D, renina e proteasi dell'HIV sono aspartil proteasi (catalisi acido-base, senza intermedio covalente). Tripsina, chimotripsina, elastasi e subtilisina sono serin proteasi.",
  src=BI)

q("u1129-107", C, "m", "137", "Come idrolizzano il legame peptidico le metalloproteasi?", [
  "Lo ione metallico del sito attivo permette all'acqua di attaccare il carbonile",
  "Lo ione metallico forma un intermedio acil-enzima stabile con il carbonile del legame",
  "Una cisteina del sito attivo attacca il carbonile come nucleofilo, come nelle serin proteasi",
  "Due aspartati attivano l'acqua senza bisogno di alcun metallo",
  "Lo ione metallico ossida il legame peptidico e lo spezza",
  ], 0,
  "Nelle metalloproteasi il metallo attiva l'acqua, che fa l'attacco nucleofilo sul carbonio carbonilico. Le cisteina proteasi funzionano come le serin proteasi (nucleofilo del sito attivo), le aspartil proteasi usano due aspartati.",
  src=BI)

q("u1129-108", C, "a", "140", "Il lisozima ha 8 cisteine unite in 4 ponti disolfuro. Che cosa suggerisce questa caratteristica?", [
  "Che lavora fuori dalla cellula, dove l'ambiente ossidante favorisce i ponti",
  "Che lavora nel citosol, dove il glutatione ridotto mantiene stabili i ponti",
  "Che usa le cisteine come nucleofili per tagliare il legame glicosidico",
  "Che è formato da quattro subunità unite da ponti disolfuro",
  "Che lega il ferro con le cisteine, come le proteine Fe-S",
  ], 0,
  "Il lisozima (129 aa) è una proteina extracellulare (bianco d'uovo, lacrime): i ponti disolfuro si formano facilmente nell'ambiente extracellulare ossidante e stabilizzano la struttura. Il citosol è riducente; la catalisi è opera di Glu35 e Asp52.",
  src=BI)

q("u1129-109", C, "l", "140–141", "Quante unità monosaccaridiche del peptidoglicano si collocano nella fessura del lisozima?", [
  "Sei, alternando NAG e NAM",
  "Due, un NAG e un NAM",
  "Quattro, tutte di NAM",
  "Otto, alternando NAG e NAM",
  "Tre, due NAG e un NAM",
  ], 0,
  "Nella fessura del lisozima entra una sequenza di sei zuccheri alternati NAG-NAM; legandoli l'enzima cambia conformazione (adattamento indotto) e taglia il legame glicosidico tra NAM e NAG.",
  src=BI)

# ── Biochimica I: inibizione e regolazione (p. 144–150) ────────────────────
q("u1129-110", "d6-inibizione", "m", "144", "Secondo la sbobina, quale rischio può comportare un farmaco che inibisce un enzima in modo irreversibile?", [
  "Il complesso covalente può creare nuovi epitopi e indurre una risposta autoimmune",
  "L'inibitore si stacca col tempo e l'enzima recupera presto tutta la sua attività",
  "L'enzima accumula substrato e supera l'inibizione, che si riduce a un aumento della Km",
  "L'inibitore viene idrolizzato dall'enzima stesso e diventa un attivatore allosterico",
  "Il legame covalente aumenta la Vmax dell'enzima e accelera tutta la via metabolica",
  ], 0,
  "Molti farmaci sono inibitori irreversibili (legame covalente). La modifica della superficie dell'enzima può però generare nuovi epitopi riconosciuti dal sistema immunitario. Un inibitore irreversibile non si stacca e non viene spiazzato dal substrato.",
  src=BI)

C = "d6-regolazione"

q("u1129-111", C, "l", "150", "Da quali subunità è formata l'aspartato transcarbamilasi?", [
  "6 catalitiche e 6 regolatrici",
  "4 catalitiche e 4 regolatrici",
  "6 catalitiche e 3 regolatrici",
  "2 catalitiche e 6 regolatrici",
  "12 subunità identiche",
  ], 0,
  "L'ATCase ha 6 subunità catalitiche e 6 regolatrici. Il CTP si lega alle subunità regolatrici (una molecola per subunità) e avvicina le catalitiche, chiudendo l'accesso ai substrati (stato T).",
  src=BI)

q("u1129-112", C, "a", "150", "Perché l'ATP attiva l'aspartato transcarbamilasi mentre il CTP la inibisce?", [
  "Molto ATP segnala energia e bisogno di nucleotidi per duplicare il DNA; il CTP è il prodotto finale della via",
  "L'ATP è il substrato dell'enzima insieme all'aspartato; il CTP compete con l'ATP nel sito attivo",
  "L'ATP fosforila l'enzima e lo porta nella forma attiva; il CTP attiva una fosfatasi che lo defosforila",
  "L'ATP stabilizza lo stato T a bassa affinità; il CTP stabilizza invece lo stato R ad alta affinità per i substrati",
  "L'ATP è il prodotto finale della via; il CTP ne è il primo substrato e la rallenta quando è in eccesso",
  ], 0,
  "L'enzima avvia la sintesi delle pirimidine (fino al CTP). Il CTP, prodotto finale, la retroinibisce; l'ATP, effettore eterotropico positivo, segnala che c'è energia per la divisione cellulare. Non è nelle sbobine, ma il Lehninger aggiunge che l'ATP, nucleotide purinico, aiuta a bilanciare purine e pirimidine.",
  src=BI)

# ── Biochimica I: coenzimi (p. 161–167) ────────────────────────────────────
C = "d7-coenzimi"

q("u1129-113", C, "l", "161", "Che cosa distingue il piridossal 5'-fosfato dalla piridossina?", [
  "Il C4' è ossidato ad aldeide e il C5' porta un fosfato",
  "Il C4' è ridotto a metile e il C5' porta un pirofosfato",
  "Il C5' è ossidato ad aldeide e il C4' porta un fosfato",
  "L'azoto dell'anello è metilato e il C4' porta un'ammina",
  "Il C4' porta un gruppo amminico e il C5' un adenilato",
  ], 0,
  "Nella piridossina (vitamina B6) il gruppo -OH sul C5' viene fosforilato e il -CH₂OH sul C4' ossidato ad aldeide: piridossale 5'-fosfato. Con un gruppo amminico al C4' si ha la piridossamina fosfato. L'aldeide forma con una lisina dell'enzima l'aldimina interna.",
  note="Sbobina di Biochimica I, p. 161: dice che la piridossina ha «un anello pirimidinico»; è un anello piridinico (un solo azoto).",
  src=BI)

q("u1129-114", C, "m", "162–163", "Quale atomo della biotina lega la CO₂, e in quali reazioni interviene la carbossibiotina?", [
  "L'azoto 1, nelle carbossilazioni che richiedono ATP",
  "Lo zolfo dell'anello tiofenico, nelle decarbossilazioni ossidative",
  "Il carbossile dell'acido valerianico, nelle carbossilazioni senza ATP",
  "L'azoto 3, nelle carbossilazioni dipendenti dalla vitamina K",
  "Il carbonio 2, nei trasferimenti di gruppi metilici",
  ], 0,
  "La biotina (anelli imidazolico e tiofenico fusi, più una catena di acido valerianico) è legata con il suo carbossile alla lisina dell'enzima (biocitina). L'azoto 1 lega la CO₂ e la carbossibiotina la cede al substrato nelle carbossilazioni ATP-dipendenti.",
  src=BI)

q("u1129-115", C, "m", "164", "Come agisce l'ametopterina (metotrexato) sulla diidrofolato reduttasi?", [
  "È un analogo del folato e la inibisce in modo competitivo, bloccando la formazione di THF",
  "Si lega in modo covalente al NADPH dell'enzima e lo rende inutilizzabile per la riduzione",
  "È un analogo del p-amminobenzoato e blocca solo la sintesi batterica del folato",
  "Inibisce la metionina sintasi e intrappola tutto il folato come metil-tetraidrofolato",
  "Ossida il tetraidrofolato a diidrofolato, consumando il NADPH della cellula",
  ], 0,
  "La diidrofolato reduttasi riduce il folato a THF in due passaggi, con due NADPH. L'ametopterina somiglia all'acido folico e compete per il sito attivo. L'analogo del p-amminobenzoato è la sulfanilamide (antibatterico).",
  src=BI)

q("u1129-116", C, "a", "166", "Perché la terapia con metotrexato provoca perdita di capelli e disturbi intestinali?", [
  "Blocca la sintesi delle basi anche nei tessuti sani a rapida divisione, come bulbi e mucosa",
  "Si accumula nei bulbi piliferi e nella mucosa intestinale, dove forma depositi tossici",
  "Inibisce la vitamina B12, che serve alla cheratina dei capelli e agli enterociti",
  "Blocca la sintesi del collagene, che sostiene sia i bulbi piliferi sia i villi della mucosa intestinale",
  "Scatena una reazione autoimmune contro le cellule epiteliali di cute e intestino",
  ], 0,
  "Gli antifolici rallentano la proliferazione delle cellule tumorali bloccando purine e dTMP, ma colpiscono anche i tessuti normali ad alto turnover (mucosa intestinale, midollo osseo, bulbi piliferi): da qui gli effetti della chemioterapia.",
  src=BI)

q("u1129-117", C, "l", "167", "Quali gruppi possono occupare la sesta posizione di coordinazione del cobalto nella vitamina B12?", [
  "Metile, cianuro o 5'-deossiadenosile",
  "Metile, formile o 5'-deossiadenosile",
  "Idrossile, istidina o metile",
  "Cianuro, ossigeno o adenosina trifosfato",
  "Metile, carbossile o adenosina",
  ], 0,
  "Il Co³⁺ è coordinato dagli azoti dell'anello corrinico e dal dimetilbenzimidazolo; il sesto ligando dà metilcobalamina (metionina sintasi), cianocobalamina o 5'-deossiadenosilcobalamina (metilmalonil-CoA mutasi).",
  src=BI)

q("u1129-118", C, "h", "165", "La serina idrossimetiltransferasi carica il THF con il metilene della serina. Un grave deficit di vitamina B6 può quindi ridurre soprattutto:", [
  "La disponibilità di metilene-THF per la sintesi del dTMP",
  "L'attività della metionina sintasi, che usa direttamente il PLP",
  "La riduzione del folato a THF da parte della diidrofolato reduttasi",
  "L'assorbimento della vitamina B12 nell'ileo legata al fattore intrinseco",
  "La carbossilazione del piruvato da parte della piruvato carbossilasi",
  ], 0,
  "La SHMT è un enzima piridossal fosfato-dipendente: senza B6 si forma meno N⁵,N¹⁰-metilene-THF, che serve alla metilazione del dUMP a dTMP (e, ridotto a metil-THF, alla metionina sintasi, che però usa B12, non PLP). DHFR usa NADPH, la piruvato carbossilasi la biotina.",
  src=BI)


# ── Biochimica II: ciclo di Krebs, visione d'insieme (p. 74, 89) ──────────
C = "m3-krebs"

q("u1129-119", C, "m", "74", "Perché il ciclo di Krebs è considerato una via a cavallo tra catabolismo e anabolismo?", [
  "Ossida l'acetil-CoA a CO₂, ma i suoi intermedi servono anche come precursori di biosintesi",
  "Ossida l'acetil-CoA di giorno, mentre di notte gira al contrario e sintetizza acetil-CoA",
  "Produce ATP nella prima metà del ciclo e ne consuma la stessa quantità nella seconda metà",
  "Si svolge in parte nella matrice e in parte nel citosol, dove gli intermedi vengono usati",
  "Ossida solo l'acetil-CoA che viene dagli zuccheri e sintetizza quello per gli acidi grassi",
  ], 0,
  "Il ciclo ossida completamente l'acetil-CoA (da zuccheri, acidi grassi e amminoacidi), ma ogni tappa produce molecole che servono a biosintesi, per esempio il citrato per gli acidi grassi; gli intermedi sottratti vengono rimpiazzati dalle reazioni anaplerotiche.",
  src=BII)

q("u1129-120", C, "a", "89", "Quale serie di abbinamenti «intermedio del ciclo di Krebs → biosintesi» è corretta?", [
  "Citrato → acidi grassi; α-chetoglutarato → glutammato; succinil-CoA → eme",
  "Citrato → eme; α-chetoglutarato → acidi grassi; succinil-CoA → glutammato",
  "Citrato → glutammato; α-chetoglutarato → eme; succinil-CoA → acidi grassi",
  "Citrato → acidi grassi; α-chetoglutarato → eme; succinil-CoA → glutammato",
  "Citrato → eme; α-chetoglutarato → glutammato; succinil-CoA → acidi grassi",
  ], 0,
  "Il citrato esce dal mitocondrio e fornisce acetil-CoA citosolico per gli acidi grassi; l'α-chetoglutarato per transaminazione dà glutammato; il succinil-CoA con la glicina forma il δ-amminolevulinato, primo passo dell'eme. La sbobina rimanda a un'immagine; gli abbinamenti sono quelli del Lehninger.",
  src=BII)


# ── Domande ragionate (h) ──────────────────────────────────────────────────
q("u1129-121", "d6-meccanismi", "h", "141–142", "Nel lisozima il Glu35 viene sostituito per mutagenesi con una glutammina. Che cosa ti aspetti?", [
  "Attività quasi nulla: manca il gruppo che protona l'ossigeno glicosidico e poi attiva l'acqua",
  "Attività invariata: la catalisi dipende solo dall'Asp52, che forma l'intermedio covalente",
  "Attività aumentata: la glutammina lega meglio il NAG nella fessura e accelera il taglio",
  "Attività invariata: il Glu35 serve solo a tenere fermo il substrato nella fessura del sito attivo",
  "Attività quasi nulla: la glutammina rompe i quattro ponti disolfuro vicini al sito attivo",
  ], 0,
  "Il Glu35 fa da acido generale (dona H⁺ all'ossigeno del legame glicosidico) e poi da base generale (prende H⁺ all'acqua che attacca il C1 del NAM), sia nel meccanismo SN1 sia nell'SN2. La glutammina non ha un gruppo dissociabile: la catalisi crolla. Ragionamento non esplicito nella sbobina (p. 141–142); il risultato sperimentale è riportato nel Lehninger.",
  src=BI)

q("u1129-122", "d6-inibizione", "h", "144, 147–148, 164", "Perché un eccesso di substrato può spiazzare l'ametopterina dalla diidrofolato reduttasi, ma non il DIPF dall'acetilcolinesterasi?", [
  "L'ametopterina è un inibitore competitivo reversibile; il DIPF lega in modo covalente la serina del sito attivo",
  "L'ametopterina lega un sito allosterico lontano dal sito attivo; il DIPF compete con l'acetilcolina nel sito attivo",
  "L'ametopterina è un inibitore incompetitivo; il DIPF è un inibitore misto che abbassa soltanto la Vmax dell'enzima",
  "L'ametopterina viene idrolizzata dalla reduttasi; il DIPF non viene riconosciuto da alcuna esterasi",
  "L'ametopterina lega solo il complesso ES; il DIPF lega solo l'enzima libero, senza substrato",
  ], 0,
  "L'ametopterina somiglia al folato e occupa il sito attivo con legami non covalenti: aumentando il substrato la si sposta (Km apparente più alta, Vmax invariata). Il DIPF fosforila covalentemente la serina dell'acetilcolinesterasi: l'enzima resta inattivo qualunque sia la concentrazione di substrato.",
  src=BI)

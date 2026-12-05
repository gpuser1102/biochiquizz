"""Giro 2026-12-05, blocco 3 – argomenti meno coperti: Biochimica II (trigliceridi, adipochine,
digestione e trasporto dei lipidi, fosfolipidi, degradazione intracellulare delle proteine,
scheletri carboniosi, transaminazione, neuroipofisi) e Biochimica I (comportamento acido-base,
legame peptidico, acidi nucleici, trascrizione, emoglobina e mioglobina, mutazioni dell'emoglobina)."""
from bank_common import q as _q

BI, BII = "Biochimica I", "Biochimica II"


def q(*a, src=BII, **k):
    _q(*a, src=src, **k)


# ── Biochimica II: trigliceridi (pp. 204–206) ──────────────────────────────
C = "m7-tg"

q("u1205-201", C, "a", "204–205", "Si somministra glicerolo marcato con ¹⁴C. Dove ti aspetti di trovarlo incorporato direttamente, come glicerolo 3-fosfato, nei trigliceridi neosintetizzati?", [
  "Nel tessuto adiposo, che lo fosforila con la propria glicerolo chinasi",
  "In fegato e tessuto adiposo, perché entrambi hanno la glicerolo chinasi",
  "Nel fegato, che ha la glicerolo chinasi e fosforila il glicerolo libero",
  "In nessuno dei due: il glicerolo libero può andare solo in gluconeogenesi",
  "Nel tessuto adiposo, che lo riceve già fosforilato dalle VLDL epatiche",
  ], 2,
  "Il fegato ha la glicerolo chinasi e usa il glicerolo libero per fare glicerolo 3-fosfato, poi fosfatidato e trigliceridi. Il tessuto adiposo non ce l'ha: il glicerolo liberato dalla lipoproteina lipasi torna al fegato e l'adipocita ricava il glicerolo 3-fosfato dal DHAP.")

q("u1205-202", C, "m", "204–205", "Nella sintesi di un trigliceride a partire dal glicerolo 3-fosfato, su quale intermedio si attacca il terzo acil-CoA?", [
  "Sul fosfatidato, prima che la fosfatidato fosfatasi ne tolga il fosfato",
  "Sul glicerolo 3-fosfato, insieme ai primi due acili, in un'unica tappa",
  "Sul CDP-diacilglicerolo, con uscita di CMP come nella via dei fosfolipidi",
  "Sul monoacilglicerolo, dopo che la lipasi ha staccato due dei tre acidi grassi",
  "Sul diacilglicerolo, dopo che la fosfatidato fosfatasi ha tolto il fosfato",
  ], 4,
  "Due acil-CoA si legano al glicerolo 3-fosfato e formano il fosfatidato; la fosfatidato fosfatasi idrolizza il fosfato e dà il diacilglicerolo, su cui si attacca il terzo acido grasso attivato. La via è la stessa nel fegato e nel tessuto adiposo.")

q("u1205-203", C, "h", "205–206", "Durante la lipolisi notturna l'adipocita riesterifica una parte degli acidi grassi che libera. Quale affermazione è coerente con la sbobina?", [
  "Il glicerolo liberato viene rifosforilato sul posto dalla glicerolo chinasi",
  "Il glicerolo liberato va al fegato; il glicerolo 3-P viene dalla gliceroneogenesi",
  "Il glicerolo 3-P viene dal glucosio, che di notte entra con il GLUT4 e l'insulina",
  "Il glicerolo 3-P arriva già fosforilato dal fegato, trasportato dalle VLDL",
  "Il glicerolo 3-P viene dal fosfatidato, liberato dai fosfolipidi di membrana",
  ], 1,
  "L'adipocita non ha la glicerolo chinasi: il glicerolo torna al fegato (dove di notte fa gluconeogenesi) e il glicerolo 3-fosfato si forma dal piruvato, via PEP carbossichinasi e DHAP. Che di notte una buona parte degli acidi grassi venga riesterificata (ciclo dei triacilgliceroli) non è nelle sbobine (Lehninger).")

# ── Biochimica II: adipochine (pp. 286–287) ────────────────────────────────
C = "m9-adipochine"

q("u1205-204", C, "h", "286–287", "Dopo alcuni giorni di digiuno i trigliceridi del tessuto adiposo si riducono. Applicando il modello della sbobina, che cosa ti aspetti?", [
  "Più leptina: più α-MSH, meno neuropeptide Y e meno fame",
  "Meno leptina: più α-MSH, meno neuropeptide Y e meno fame",
  "Più leptina: meno α-MSH, più neuropeptide Y e più termogenesi",
  "Meno leptina: meno α-MSH, più neuropeptide Y e più fame",
  "Meno leptina: più noradrenalina sui β3 e più termogenesi",
  ], 3,
  "La leptina è prodotta dal tessuto adiposo quando aumentano i trigliceridi accumulati. Se cala, i neuroni del nucleo arcuato producono meno POMC (α-MSH) e il neuropeptide Y non è più frenato: aumenta la fame e si riduce la termogenesi. Il ragionamento sul digiuno è l'inverso di quello della sbobina (Lehninger).")

# ── Biochimica II: digestione dei lipidi (pp. 172–175) ─────────────────────
C = "m7-digestione"

q("u1205-205", C, "l", "173", "Che cosa distingue l'acido colico dall'acido chenodeossicolico?", [
  "Il colico ha un OH in meno in posizione 7",
  "Il chenodeossicolico è coniugato con taurina",
  "Il colico ha un OH in più in posizione 12",
  "Il chenodeossicolico è un sale biliare secondario",
  "Il colico è coniugato con glucuronato, non con glicina",
  ], 2,
  "Sono entrambi sali biliari primari, fatti dal fegato dopo l'idrossilazione in 7α del colesterolo: il colico è idrossilato in 7 e 12, il chenodeossicolico solo in 7 (oltre all'OH in 3 del colesterolo). Tutti e due possono essere coniugati con glicina o taurina.")

q("u1205-206", C, "f", "172, 175", "Che cosa entra nell'enterocita dopo l'azione della lipasi pancreatica, e che cosa ne fa la cellula?", [
  "Trigliceridi interi, che la cellula idrolizza con una sua lipasi",
  "Acidi grassi e monoacilglicerolo, con cui riforma i trigliceridi",
  "Glicerolo e acidi grassi, che la cellula ossida subito per energia",
  "Acidi grassi e monoacilglicerolo, che passano nel sangue con l'albumina",
  "Solo glicerolo, perché gli acidi grassi restano legati ai sali biliari",
  ], 1,
  "La lipasi pancreatica stacca i due acidi grassi esterni e lascia un monoacilglicerolo; questi prodotti entrano nell'enterocita, dove il trigliceride viene ricostituito e impacchettato nei chilomicroni.")

q("u1205-207", C, "m", "175", "Perché la bilirubina viaggia dalla milza al fegato legata all'albumina?", [
  "Perché è molto idrofilica e il rene la filtrerebbe subito",
  "Perché l'albumina la coniuga con il glucuronato nel plasma",
  "Perché l'albumina la riduce da biliverdina durante il trasporto",
  "Perché senza albumina si legherebbe al ferro dell'emoglobina",
  "Perché è idrofobica e da sola non si scioglie nel plasma",
  ], 4,
  "La bilirubina è idrofobica: come gli acidi grassi liberi, nel sangue viaggia legata all'albumina. Nel fegato viene coniugata con acido glucuronico, che la rende più solubile, e passa nella bile.")

q("u1205-208", C, "h", "172–175", "Un paziente ha feci grasse (steatorrea), ma la bile arriva normalmente nell'intestino. Quale deficit è più coerente con il meccanismo della sbobina?", [
  "Del pancreas esocrino, che secerne la lipasi insieme alla colipasi",
  "Della lipoproteina lipasi, che idrolizza i trigliceridi dei chilomicroni",
  "Della lipasi ormone-sensibile, che scinde il diacilglicerolo nell'adipe",
  "Della 7α-idrossilasi, che avvia la sintesi dei sali biliari nel fegato",
  "Dell'albumina, che trasporta al fegato la bilirubina non coniugata",
  ], 0,
  "Se la bile c'è, manca l'enzima: senza lipasi pancreatica (e colipasi, che sposta il coperchio del sito attivo) i trigliceridi non vengono digeriti né assorbiti. Lipoproteina lipasi e lipasi ormone-sensibile agiscono dopo l'assorbimento.")

q("u1205-209", C, "m", "174", "Che fine fanno i sali biliari dopo aver emulsionato i lipidi nell'intestino tenue?", [
  "Vengono tutti assorbiti con i lipidi e trasportati nei chilomicroni",
  "Vengono tutti eliminati con le feci, e il fegato li risintetizza ogni volta da capo",
  "Vengono assorbiti dall'enterocita e ossidati a CO₂ per produrre energia",
  "In parte tornano al fegato con la circolazione portale, il resto va nelle feci",
  "Vengono coniugati con glucuronato nell'intestino e assorbiti come bilirubina",
  ], 3,
  "La sbobina descrive un ricircolo: parte dei sali biliari, primari e secondari, rientra nel fegato con la circolazione portale e parte esce con le feci. Che la quota riassorbita sia la grande maggioranza (circa il 95%, nell'ileo) non è nelle sbobine (Lehninger).")

# ── Biochimica II: fosfolipidi (pp. 207–208) ───────────────────────────────
C = "m7-fosfolipidi"

q("u1205-210", C, "a", "207–208", "Una cellula ha poco CTP disponibile. Quali vie di sintesi dei fosfolipidi descritte nella sbobina ne risentono?", [
  "Solo quella del fosfatidilinositolo, che attiva il diacilglicerolo come CDP-DAG",
  "Solo quella della fosfatidilcolina, che attiva la testa polare come CDP-colina",
  "Entrambe, perché sia il CDP-diacilglicerolo sia la CDP-colina richiedono CTP",
  "Nessuna, perché nelle due vie il CTP può essere sostituito dall'ATP",
  "Solo la sintesi dei trigliceridi, che passa per il CDP-diacilglicerolo",
  ], 2,
  "Nella prima strategia il fosfatidato reagisce con CTP e forma il CDP-diacilglicerolo; nella seconda la fosfocolina reagisce con CTP e forma la CDP-colina. In entrambe esce poi CMP. I trigliceridi non usano nucleotidi citidinici.")

# ── Biochimica II: trasporto dei lipidi (pp. 175–180) ──────────────────────
C = "m7-trasporto"

q("u1205-211", C, "f", "175", "Per quale via i chilomicroni, usciti dall'enterocita, raggiungono la circolazione sanguigna?", [
  "Per la vena porta, che li porta direttamente al fegato",
  "Per i capillari dei villi, come il glucosio e gli amminoacidi",
  "Per la bile, che li riporta al fegato e poi nel sangue",
  "Per l'arteria mesenterica, che li distribuisce ai tessuti",
  "Per il sistema linfatico, da cui poi passano nel sangue",
  ], 4,
  "I chilomicroni passano dal sistema linfatico al sangue, che li porta al tessuto adiposo e in parte al muscolo; solo i residui, svuotati dei trigliceridi, arrivano al fegato.")

q("u1205-212", C, "h", "176", "Nel tessuto adiposo l'espressione della lipoproteina lipasi è aumentata dall'insulina, in altri distretti (come il cuore) da adrenalina o glucagone. Che cosa ne consegue durante il digiuno notturno?", [
  "Gli acidi grassi delle VLDL vengono accumulati soprattutto nel tessuto adiposo di riserva",
  "Le VLDL non vengono idrolizzate da nessun tessuto fino al pasto successivo",
  "Gli acidi grassi delle VLDL vanno soprattutto al cuore e meno al tessuto adiposo",
  "Il cuore capta le VLDL intere per endocitosi, senza alcun bisogno della lipasi",
  "Il glicerolo delle VLDL entra nel cuore e vi alimenta la gluconeogenesi",
  ], 2,
  "Di notte l'insulina è bassa: la lipoproteina lipasi del tessuto adiposo cala, mentre quella del cuore, sostenuta da glucagone e adrenalina, resta attiva. Così i trigliceridi in circolo vanno ai tessuti che li usano per energia invece che a quello di riserva.")

q("u1205-213", C, "a", "179", "Un farmaco blocca i recettori α2-adrenergici dell'adipocita. Che cosa ti aspetti in condizioni di riposo?", [
  "Più AMPc e più lipolisi, perché si toglie il freno della proteina Gi",
  "Meno AMPc e meno lipolisi, perché viene meno lo stimolo della proteina Gs",
  "Nessun effetto, perché a riposo non ci sono catecolammine nel sangue",
  "Meno lipolisi, perché gli α2 attivano direttamente la lipasi ormone-sensibile",
  "Più lipolisi, perché gli α2 normalmente degradano la lipasi ATGL",
  ], 0,
  "Secondo la sbobina il livello basale di catecolammine, attraverso gli α2, attiva una proteina Gi che inibisce l'adenilato ciclasi e frena la lipolisi. Bloccando gli α2 il freno scompare: sale l'AMPc e la PKA fosforila perilipine e lipasi ormone-sensibile.")

# ── Biochimica II: degradazione intracellulare delle proteine (pp. 233–237) ─
C = "m8-lisosomi"

q("u1205-214", C, "m", "234", "Perché esiste un solo gene per E1, pochi geni per E2 e moltissimi geni per E3?", [
  "Perché E3 consuma ATP e ne servono molte copie per ogni reazione",
  "Perché E3 riconosce la proteina bersaglio, e i bersagli sono moltissimi",
  "Perché E1 riconosce il bersaglio, mentre E3 allunga solo la catena",
  "Perché E3 forma il tioestere con l'ubiquitina appena attivata dall'ATP",
  "Perché E1 ed E2 vengono degradati dal proteasoma insieme alla proteina bersaglio",
  ], 1,
  "E1 attiva l'ubiquitina (con ATP, via ubiquitina-AMP e tioestere) ed E2 la riceve come tioestere; E3 riconosce sia E2 carica sia le caratteristiche della proteina da degradare. Per questo servono tante E3 diverse quante sono le classi di bersagli.")

q("u1205-215", C, "f", "235", "Che fine fa l'ubiquitina quando la proteina marcata viene degradata dal proteasoma?", [
  "Viene degradata insieme alla proteina, in frammenti di 7–9 residui",
  "Resta legata ai peptidi che escono dal complesso catalitico 20S",
  "Viene portata al lisosoma e idrolizzata dalle proteasi acide",
  "Un'isopeptidasi del 19S la stacca intatta e la rende riutilizzabile",
  "Viene trasferita di nuovo a E1, senza consumo di ATP, come tioestere",
  ], 3,
  "Il complesso regolatore 19S contiene un'isopeptidasi che taglia il legame tra ubiquitina e bersaglio e la rilascia senza modificarla: l'ubiquitina torna disponibile per marcare altre proteine.")

q("u1205-216", C, "a", "235", "Nel fegato c'è grande abbondanza di colesterolo e steroli. Come contribuisce il sistema ubiquitina-proteasoma a ridurre la sintesi di colesterolo?", [
  "Il proteasoma degrada le LDL captate insieme al loro recettore",
  "L'ubiquitina lega la HMG-CoA reduttasi e la inibisce allostericamente",
  "Insig porta la HMG-CoA reduttasi nel lisosoma, dove viene digerita dalle proteasi",
  "Il proteasoma degrada l'mRNA della HMG-CoA reduttasi nel citosol",
  "Insig fa ubiquitinare la HMG-CoA reduttasi, poi degradata dal proteasoma",
  ], 4,
  "In presenza di molti steroli la proteina Insig facilita l'ubiquitinazione della HMG-CoA reduttasi, che viene poi distrutta dal proteasoma: è uno degli esempi della sbobina di enzimi eliminati quando non servono più.")

q("u1205-217", C, "f", "236", "Come si mantiene il pH di circa 4 all'interno del lisosoma?", [
  "Una pompa protonica consuma ATP e porta H⁺ dentro il lisosoma",
  "Le proteasi lisosomiali liberano H⁺ quando idrolizzano i legami peptidici",
  "Un antiporto H⁺/Na⁺ sfrutta il gradiente del sodio creato dalla pompa",
  "L'acido lattico prodotto dalla glicolisi si accumula nel lisosoma",
  "Il lisosoma contiene molti fosfati acidi che non riescono a uscire",
  ], 0,
  "Una pompa protonica ATP-dipendente (l'ATPasi di tipo V, la stessa degli osteoclasti) porta protoni nel lisosoma; il pH acido attiva le proteasi lisosomiali.")

q("u1205-218", C, "h", "235–236", "Una cellula viene trattata con un inibitore delle subunità β del complesso 20S. Quale insieme di effetti è coerente con la sbobina?", [
  "Si accumula ubiquitina libera; aumenta la presentazione di antigeni sul MHC",
  "Si accumulano frammenti di 7–9 residui; l'ubiquitina non viene più attivata",
  "Si accumulano proteine poliubiquitinate; cala la presentazione sul MHC",
  "Si accumula ubiquitina-AMP su E1; le proteine vengono degradate nel lisosoma",
  "Non cambia nulla, perché le subunità β hanno solo funzione strutturale",
  ], 2,
  "L'attività proteasica del 20S è nelle subunità β (treonina catalitica). Se è bloccata, le proteine marcate con catene di ubiquitina sulla lisina 48 non vengono demolite e mancano i peptidi di 7–9 residui presentati sul complesso maggiore di istocompatibilità.")

# ── Biochimica II: scheletri carboniosi (pp. 241, 256–258) ─────────────────
C = "m8-scheletri"

q("u1205-219", C, "l", "257", "Quale enzima converte l'acetoacetil-CoA prodotto dagli amminoacidi chetogenetici in acetil-CoA?", [
  "HMG-CoA sintasi", "Succinil-CoA transferasi", "Acetil-CoA carbossilasi", "Tiolasi", "Citrato liasi"], 3,
  "L'acetoacetil-CoA reagisce con un CoA e la tiolasi lo scinde in due acetil-CoA. È uno dei motivi per cui gli scheletri che danno acetoacetil-CoA sono chetogenetici.")

q("u1205-220", C, "m", "258", "Quale sequenza porta dal 3-fosfoglicerato alla serina?", [
  "Ossidazione con NAD⁺, transaminazione con il glutammato, rimozione del fosfato",
  "Transaminazione con il glutammato, ossidazione con NAD⁺, rimozione del fosfato",
  "Rimozione del fosfato, ossidazione con NAD⁺, transaminazione con il glutammato",
  "Riduzione con NADH, transaminazione con l'alanina, rimozione del fosfato",
  "Ossidazione con FAD, amminazione con NH₄⁺ libero, rimozione del fosfato",
  ], 0,
  "Il 3-fosfoglicerato viene ossidato (NAD⁺) a 3-fosfoidrossipiruvato, che il glutammato transamina a 3-fosfoserina; l'eliminazione del fosfato dà la serina, precursore anche di etanolammina e colina.")

q("u1205-221", C, "f", "241, 257", "Oltre a piruvato, α-chetoglutarato e succinil-CoA, gli scheletri carboniosi raggiungono altri intermedi del ciclo di Krebs. A quale arriva quello dell'aspartato?", [
  "Malato", "Ossalacetato", "Succinil-CoA", "Citrato", "α-chetoglutarato"], 1,
  "Con l'aspartato transaminasi l'aspartato cede il gruppo amminico all'α-chetoglutarato e diventa ossalacetato: per questo la reazione è anaplerotica e l'aspartato è glucogenetico.")

q("u1205-222", C, "h", "257", "Lo scheletro di un amminoacido dà, alla fine della degradazione, solo acetil-CoA o acetoacetil-CoA. Che cosa NON può fare?", [
  "Formare corpi chetonici nel fegato durante il digiuno",
  "Essere ossidato completamente a CO₂ nel ciclo di Krebs",
  "Dare acetil-CoA per la sintesi degli acidi grassi",
  "Dare acetil-CoA per la sintesi del colesterolo",
  "Contribuire alla sintesi netta di glucosio nel fegato",
  ], 4,
  "L'acetil-CoA non può diventare piruvato o ossalacetato: i due carboni che entrano nel ciclo di Krebs escono come CO₂. Per questo leucina e lisina, esclusivamente chetogenetiche, non danno glucosio, ma possono dare corpi chetonici, acidi grassi, colesterolo o energia.")

# ── Biochimica II: transaminazione (pp. 239–245) ───────────────────────────
C = "m8-transaminazione"

q("u1205-223", C, "l", "239", "Come si forma il piridossal 5'-fosfato a partire dalla piridossina della dieta?", [
  "Ossidazione dell'aldeide ad acido carbossilico, poi fosforilazione con GTP",
  "Fosforilazione con ATP, poi transaminazione del gruppo in posizione 4",
  "Fosforilazione in 5' con ATP, poi ossidazione dell'alcol in 4 ad aldeide",
  "Riduzione dell'alcol in posizione 4, poi fosforilazione con ATP in 3'",
  "Adenilazione con ATP in 5', poi rilascio di AMP e ossidazione in 4",
  ], 2,
  "La piridossina viene fosforilata in 5' da una chinasi ATP-dipendente; poi il gruppo alcolico in posizione 4 viene ossidato ad aldeide, il gruppo che forma la base di Schiff con la lisina dell'enzima e con l'amminoacido substrato.",
  note="Sbobina di Biochimica II, p. 239: la seconda tappa è attribuita a una «piridossina deidrogenasi NADP-dipendente». Nei testi di riferimento l'enzima è la piridossina (piridossammina) 5'-fosfato ossidasi, che usa FMN e O₂.")

q("u1205-224", C, "a", "243", "Un paziente ha transaminasi molto elevate nel sangue, mentre troponina e CK-MB sono normali. Che cosa è più probabile?", [
  "Una necrosi epatica, per esempio da epatite virale",
  "Un infarto del miocardio avvenuto due giorni prima",
  "Una carenza grave di vitamina B6 nella dieta",
  "Un deficit ereditario di glutammato deidrogenasi",
  "Un infarto del miocardio iniziato da meno di un'ora",
  ], 0,
  "Le transaminasi sono un ottimo marker di danno epatico (epatiti, steatosi grave, cirrosi, calcoli). Nell'infarto salgono solo dopo 24–48 ore, quando troponina e CK-MB, marker precoci, sono già elevate.")

q("u1205-225", C, "m", "243–244", "Perché la sola transaminazione non basta a eliminare l'azoto di un amminoacido destinato a scopi energetici?", [
  "Perché le transaminasi sono reversibili solo nel cuore",
  "Perché il PLP si consuma e va risintetizzato a ogni singola reazione",
  "Perché le transaminasi liberano NH₃ nel citosol del muscolo",
  "Perché il gruppo amminico viene solo trasferito, non liberato",
  "Perché le transaminasi agiscono solo sugli α-chetoacidi",
  ], 3,
  "Nella transaminazione il gruppo amminico passa dall'amminoacido all'α-chetoglutarato e forma glutammato, ma non si stacca. Per liberarlo come NH₄⁺ serve la deaminazione ossidativa del glutammato da parte della glutammato deidrogenasi (transdeaminazione).")

# ── Biochimica II: neuroipofisi (pp. 280–283, 288) ─────────────────────────
C = "m9-neuroipofisi"

q("u1205-227", C, "m", "280", "Vasopressina e ossitocina hanno la stessa lunghezza e lo stesso ponte disolfuro. Come fanno i tessuti a rispondere all'una e non all'altra?", [
  "Le due vengono rilasciate da ghiandole diverse dell'ipofisi",
  "L'ossitocina viaggia legata alla neurofisina, la vasopressina libera",
  "La vasopressina agisce solo dopo la rimozione del ponte disolfuro",
  "Le due agiscono sugli stessi recettori, ma a concentrazioni diverse",
  "I recettori riconoscono i due amminoacidi che le distinguono",
  ], 4,
  "I due nonapeptidi differiscono solo per due residui: sono proprio questi che i rispettivi recettori riconoscono. Entrambi sono rilasciati dalla neuroipofisi e accompagnati lungo l'assone dalla neurofisina.")

q("u1205-228", C, "f", "283", "Che cosa ha mostrato l'esperimento del «gioco di investimento» condotto in Svizzera sull'ossitocina?", [
  "Chi la riceveva diventava più competitivo e prestava meno denaro",
  "Chi la riceveva ricordava meglio le cifre del gioco",
  "Chi la riceveva trasferiva più denaro agli altri, cioè si fidava di più",
  "Chi la riceveva aveva più sete e beveva di più durante il gioco",
  "Chi la riceveva non mostrava alcuna differenza rispetto agli altri studenti",
  ], 2,
  "Gli studenti trattati con ossitocina trasferivano una quantità di denaro maggiore: oltre a contrazione uterina ed eiezione del latte, l'ossitocina sembra aumentare la fiducia e l'attaccamento.")

q("u1205-229", C, "a", "282", "Due pazienti urinano molto: il primo ha glucosio nelle urine, il secondo urine diluite senza glucosio. Qual è il meccanismo della poliuria nel primo?", [
  "La vasopressina non viene secreta e manca il riassorbimento facoltativo",
  "L'insulina blocca le acquaporine 2 del dotto collettore",
  "Il glucosio filtrato inibisce la secrezione di vasopressina",
  "Il glucosio filtrato oltre la soglia trascina con sé molta acqua",
  "Le acquaporine 3 basolaterali vengono degradate dal glucosio",
  ], 3,
  "Nel diabete mellito, sopra circa 180 mg/dl di glicemia il glucosio compare nelle urine e porta con sé acqua (diuresi osmotica). Nel diabete insipido invece manca l'azione della vasopressina e l'acqua non viene riassorbita: urine abbondanti ma «insipide».")

# ── Biochimica I: comportamento acido-base (pp. 17–19) ─────────────────────
C = "d2-acidobase"

q("u1205-230", C, "f", "18–19", "Che carica netta ha il glutammato libero a pH 7?", [
  "0", "−1", "+1", "−2", "+2"], 1,
  "A pH 7 entrambi i carbossili (α e laterale, pK ≈ 2,2 e 4,3) sono deprotonati (−2) e l'α-amminico (pK ≈ 9,7) è protonato (+1): carica netta −1.",
  src=BI)

q("u1205-231", C, "m", "17", "Nella glicina il pK dell'α-NH₃⁺ è circa 9,6, più basso di quello della metilammina (≈ 10,6). Perché?", [
  "Il carbossile vicino attira elettroni e favorisce la perdita del protone",
  "Il carbossile vicino cede elettroni e trattiene il protone sull'azoto",
  "La glicina non è chirale e il suo azoto è meno esposto al solvente",
  "Nella glicina il gruppo amminico forma un legame peptidico interno",
  "Il gruppo amminico della glicina è secondario, quello della metilammina primario",
  ], 0,
  "I due gruppi si influenzano a vicenda: il carbossile, elettron-attrattore, rende più acido l'NH₃⁺ (pK più basso), così come l'NH₃⁺ abbassa il pK del carbossile (2,3 contro 4,8 dell'acido acetico). Il valore della metilammina non è nella sbobina (Lehninger).",
  src=BI)

q("u1205-232", C, "a", "19", "Nell'istidina libera la catena laterale ha pK ≈ 6,0. A pH 7, quale frazione degli imidazoli è protonata?", [
  "Circa il 50%", "Circa il 91%", "Circa l'1%", "Circa il 9%", "Circa il 99%"], 3,
  "Un'unità di pH sopra il pK il rapporto forma deprotonata/protonata è 10:1: è protonato circa 1 imidazolo su 11. Per questo l'istidina può sia cedere sia accettare protoni nei siti catalitici. L'equazione di Henderson-Hasselbalch non è nelle sbobine (Lehninger).",
  src=BI)

q("u1205-233", C, "h", "17–19", "Glutammato (pI ≈ 3,2), glicina (pI ≈ 6,0) e lisina (pI ≈ 9,7) vengono sottoposti a elettroforesi a pH 6,0. Come si comportano?", [
  "Tutti e tre verso il polo +, il glutammato più velocemente",
  "Glutammato verso il polo −, lisina verso il polo +, glicina ferma",
  "Glutammato verso il polo +, lisina verso il polo −, glicina quasi ferma",
  "Glicina verso il polo +, mentre glutammato e lisina restano fermi al centro",
  "Tutti e tre verso il polo −, perché a pH 6 sono tutti protonati",
  ], 2,
  "Sopra il proprio pI un amminoacido è carico negativamente e migra verso il polo positivo (glutammato); sotto il pI è positivo e va verso il polo negativo (lisina); al pI la carica netta è 0 (glicina, quasi ferma). Il pI della lisina non è nella sbobina (Lehninger).",
  src=BI)

# ── Biochimica I: legame peptidico (pp. 26–27) ─────────────────────────────
C = "d2-peptidico"

q("u1205-234", C, "f", "26", "Nel nome sistematico del glutatione, γ-glutammil-cisteinil-glicina, quale residuo mantiene il nome intero?", [
  "L'N-terminale, il glutammato",
  "Il residuo centrale, la cisteina",
  "Nessuno: tutti prendono la desinenza -il",
  "Il residuo con il gruppo tiolico libero",
  "Il C-terminale, la glicina",
  ], 4,
  "La sequenza si scrive dall'N-terminale: tutti i residui prendono la desinenza -il tranne il C-terminale, che mantiene il nome intero. Che nel glutatione il glutammato sia legato alla cisteina con il carbossile γ della catena laterale non è nelle sbobine (Lehninger).",
  src=BI)

q("u1205-235", C, "l", "27", "Quanti atomi del gruppo peptidico giacciono sullo stesso piano, per effetto della risonanza?", [
  "Tre: C, O e N",
  "Quattro: C, O, N e H",
  "Cinque: Cα, C, O, N e H",
  "Sei: Cα, C, O, N, H e il Cα successivo",
  "Otto: tutti gli atomi dei due residui legati",
  ], 3,
  "Il parziale carattere di doppio legame C–N rende il gruppo planare: i due Cα, il C e l'O carbonilici, l'N e il suo H stanno sullo stesso piano, e la catena ruota solo attorno ai legami φ e ψ. Il numero di sei atomi non è nella sbobina (Lehninger).",
  src=BI)

q("u1205-236", C, "a", "26–27", "Qual è la carica netta del tetrapeptide Ala-Glu-Lys-Gly a pH 1 e a pH 12?", [
  "+2 a pH 1, −2 a pH 12",
  "+1 a pH 1, −1 a pH 12",
  "+2 a pH 1, −1 a pH 12",
  "+1 a pH 1, −2 a pH 12",
  "0 a pH 1, 0 a pH 12",
  ], 0,
  "A pH 1 sono protonati l'N-terminale e la lisina (+2), mentre C-terminale e glutammato sono neutri. A pH 12 N-terminale e lisina hanno perso il protone e i due carbossili sono negativi (−2); a pH 7 la carica è 0. I pK delle estremità (≈ 9,6 e 2,2) sono nella sbobina, quello della lisina (≈ 10,5) no (Lehninger).",
  src=BI)

# ── Biochimica I: acidi nucleici (pp. 223–228) ─────────────────────────────
C = "d13-acidi"

q("u1205-237", C, "f", "224–225", "Che cosa distingue un nucleoside da un nucleotide?", [
  "Il nucleoside contiene ribosio, il nucleotide deossiribosio",
  "Il nucleoside non ha il gruppo fosfato in 5' dello zucchero",
  "Il nucleoside ha la base legata al C3' invece che al C1'",
  "Il nucleoside contiene solo purine, il nucleotide anche pirimidine",
  "Il nucleoside è il polimero, il nucleotide il suo monomero",
  ], 1,
  "Nucleoside = base + zucchero, uniti dal legame N-glicosidico sul C1'; aggiungendo un fosfato in 5' si ottiene il nucleotide, l'unità che polimerizza negli acidi nucleici.",
  src=BI)

q("u1205-238", C, "m", "226", "Che cosa NON riuscì a stabilire Griffith con il suo esperimento sugli pneumococchi?", [
  "Che i batteri S uccisi dal calore da soli non uccidono i topi",
  "Che i batteri R vivi da soli non sono virulenti",
  "Che qualcosa dei batteri S morti trasforma i batteri R",
  "Che la trasformazione dei batteri R è un cambiamento ereditario",
  "Che il fattore di trasformazione era un acido nucleico",
  ], 4,
  "Griffith mostrò che un «fattore di trasformazione» dei batteri S morti rendeva virulenti, in modo ereditario, i batteri R vivi, ma non ne identificò la natura chimica. Che il materiale genetico fosse il DNA lo provò definitivamente l'esperimento di Hershey e Chase.",
  src=BI)

q("u1205-239", C, "m", "228", "Quale di queste NON contribuisce a stabilizzare la doppia elica del DNA B, secondo la sbobina?", [
  "I legami a idrogeno tra le basi complementari",
  "Le interazioni idrofobiche tra le basi all'interno",
  "I legami covalenti tra le basi dei due filamenti",
  "Le interazioni dei fosfati con cationi come il Mg²⁺",
  "I legami a idrogeno dello scheletro con l'acqua",
  ], 2,
  "I due filamenti non sono uniti da legami covalenti: la doppia elica è tenuta insieme da legami a idrogeno (2 per A:T, 3 per G:C), interazioni idrofobiche delle basi all'interno e schermatura delle cariche dei fosfati da parte dei cationi; lo scheletro zucchero-fosfato forma legami a idrogeno con l'acqua.",
  src=BI)

q("u1205-240", C, "a", "227–228", "Un tratto di DNA a doppio filamento di 100 paia di basi contiene il 30% di adenina. Quanti legami a idrogeno tengono unite le sue basi?", [
  "240", "270", "260", "230", "200"], 0,
  "Su 200 basi, 60 sono A e 60 T: 60 coppie A:T con 2 legami ciascuna (120). Le restanti 80 sono G e C: 40 coppie G:C con 3 legami ciascuna (120). Totale 240.",
  src=BI)

q("u1205-241", C, "m", "227", "Perché Hershey e Chase marcarono le proteine del fago con ³⁵S e il DNA con ³²P?", [
  "Lo zolfo è nel DNA e non nelle proteine; il fosforo il contrario",
  "Lo zolfo è nelle basi azotate; il fosforo nei gruppi R degli amminoacidi",
  "I due isotopi hanno la stessa emivita e sono facili da confrontare",
  "Lo zolfo è nelle proteine e non nel DNA; il fosforo il contrario",
  "Zolfo e fosforo marcano entrambi i componenti, ma in proporzioni diverse",
  ], 3,
  "Le proteine contengono zolfo (cisteina e metionina), assente nel DNA; il DNA è ricco di fosforo, normalmente assente nelle proteine. Così ciascun isotopo segue uno solo dei due componenti del fago.",
  src=BI)

# ── Biochimica I: trascrizione (pp. 241–244) ───────────────────────────────
C = "d13-trascrizione"

q("u1205-242", C, "f", "243", "Quale RNA polimerasi eucariotica si trova nel nucleolo e sintetizza i precursori di molti rRNA?", [
  "La RNA polimerasi II", "La RNA polimerasi III", "La RNA polimerasi I", "La primasi", "La RNA polimerasi mitocondriale"], 2,
  "La pol I sta nel nucleolo e fa i precursori degli rRNA; la pol II, nel nucleoplasma, i precursori degli mRNA; la pol III tRNA, rRNA 5S e altri piccoli RNA.",
  src=BI)

q("u1205-243", C, "a", "244", "Una mutazione impedisce al TFIIB di legare la TBP già posizionata sul TATA box. Che cosa succede all'inizio della trascrizione della RNA polimerasi II?", [
  "La TBP non riesce più a legare il TATA box né a piegare il DNA",
  "Il DNA viene piegato, ma il TFIIF non porta la polimerasi sul promotore",
  "La polimerasi viene reclutata, ma il TFIIH non ne fosforila la coda",
  "Il TFIIF si lega da solo al TATA box e la trascrizione parte normalmente",
  "La polimerasi si lega e trascrive, ma senza fermarsi al terminatore",
  ], 1,
  "La TBP lega il TATA box e piega il DNA; il TFIIB si lega alla TBP e richiama il TFIIF, che porta con sé la RNA polimerasi II. Senza il legame TFIIB-TBP il complesso si ferma dopo la piega del DNA e la polimerasi non arriva al promotore.",
  src=BI)

q("u1205-244", C, "a", "241–243", "Una mutazione altera la sequenza conservata a −10 di un promotore di E. coli. Quale conseguenza è più probabile?", [
  "Il fattore σ riconosce peggio il promotore e il gene viene trascritto meno",
  "Il nucleo α₂ββ' perde l'attività catalitica e non allunga più l'RNA",
  "L'RNA si interrompe prima, perché manca la sequenza poli-U finale",
  "La subunità σ non si stacca più dalla polimerasi durante l'allungamento",
  "Il gene viene trascritto lo stesso, perché il −10 non fa parte del promotore",
  ], 0,
  "Le regioni a −10 e −35 sono il promotore riconosciuto dal fattore σ, che porta l'enzima sul sito di inizio; se mutate hanno effetti marcati sulla trascrizione. L'attività catalitica sta nelle subunità β e β' e non dipende dalla sequenza del promotore.",
  src=BI)

q("u1205-245", C, "l", "244", "Quale fattore generale della trascrizione della RNA polimerasi II possiede sia attività elicasica sia attività chinasica?", [
  "TFIIB", "TFIIE", "TFIIF", "TFIIH", "TBP"], 3,
  "Il TFIIH svolge la doppia elica al promotore idrolizzando ATP e fosforila la coda C-terminale della polimerasi, che così può lasciare il complesso di pre-inizio e passare all'allungamento.",
  note="Sbobina di Biochimica I, p. 244: c'è scritto che il TFIIE è «un enzima ad attività ATPasica ed elicasica». L'elicasi che svolge il DNA al promotore è il TFIIH, che ha anche l'attività chinasica; il TFIIE serve a reclutare il TFIIH (Lehninger).",
  src=BI)

# ── Biochimica I: emoglobina e mioglobina (pp. 68, 73–75) ──────────────────
C = "d4-hbmb"

q("u1205-246", C, "m", "74–75", "Perché il coefficiente di Hill dell'emoglobina è circa 2,8 e non 4?", [
  "Perché solo tre delle quattro subunità legano l'ossigeno",
  "Perché una subunità ha sempre il ferro nello stato ferrico",
  "Perché a 26 mmHg sono occupati in media 2,8 siti su 4",
  "Perché le catene α non sono cooperative, mentre le catene β sì",
  "Perché la cooperatività è parziale: 4 sarebbe quella totale",
  ], 4,
  "Il valore massimo teorico corrisponde al numero di siti (4), cioè al caso in cui ogni legame influenzi completamente il successivo. Nell'emoglobina la cooperatività è solo parziale (2,8); la mioglobina, senza cooperatività, ha 1.",
  src=BI)

q("u1205-247", C, "a", "68", "Normalmente un litro di sangue porta circa 200 ml di O₂ legato all'emoglobina (15 g/100 ml). Quanto ne porta circa, a saturazione normale, un paziente anemico con 7,5 g/100 ml?", [
  "Circa 200 ml, perché la saturazione resta del 97%",
  "Circa 100 ml, più i 3 ml circa di O₂ disciolto",
  "Circa 50 ml, perché manca anche la cooperatività",
  "Circa 3 ml, solo l'O₂ disciolto nel plasma",
  "Circa 150 ml, perché aumenta il 2,3-BPG",
  ], 1,
  "L'O₂ legato è proporzionale alla quantità di emoglobina: dimezzandola si dimezza il contenuto di O₂ legato, anche se la saturazione percentuale è normale. L'O₂ disciolto resta circa 3 ml per litro.",
  src=BI)

# ── Biochimica I: mutazioni dell'emoglobina (pp. 88–94) ────────────────────
C = "d4-mutazioni"

q("u1205-249", C, "a", "88", "Una sostituzione colpisce un residuo dell'interfaccia α1β2. Perché è più probabile che sia patologica rispetto a una sostituzione sulla superficie esposta?", [
  "Perché lì ci sono i contatti di scorrimento della transizione T ↔ R",
  "Perché α1β2 è il sito dove si lega l'eme di entrambe le catene",
  "Perché α1β2 è il sito di legame dell'O₂ sulle catene β",
  "Perché α1β2 è l'unica interfaccia tenuta insieme da ponti disolfuro covalenti",
  "Perché α1β2 contiene il sito di legame del 2,3-BPG nella forma ossi",
  ], 0,
  "Le sostituzioni silenti stanno di solito sulla superficie; quelle patologiche nella tasca dell'eme e nelle zone di contatto, soprattutto α1β2, dove i contatti di scorrimento permettono la rotazione tra protomeri: una mutazione lì può bloccare il passaggio tra forma deossi e forma ossi.",
  src=BI)

q("u1205-250", C, "h", "93–94", "Un adulto ha due dei quattro geni α non funzionanti. Quale quadro è più probabile?", [
  "Malattia da HbH, con tetrameri β4 che non cedono l'O₂",
  "Idrope fetale, con emoglobina di Bart (γ4) incompatibile con la vita",
  "Tratto α-talassemico, con anemia lieve o assente e microcitosi",
  "Talassemia major, con anemia grave e dipendenza da trasfusioni",
  "Anemia falciforme, con polimerizzazione dell'emoglobina deossi",
  ], 2,
  "Con un gene α non funzionante si ha il portatore silente; con due le catene α sono ridotte ma bastano a formare HbA (anemia lieve e microcitica: non è nelle sbobine); con tre si forma l'HbH (β4); con quattro, nel feto, l'Hb di Bart (γ4).",
  note="Sbobina di Biochimica I, p. 94: chiama «talassemia Major» la condizione con due geni α non espressi e due funzionali. Con due geni α su quattro si ha un tratto α-talassemico (talassemia minor), di solito lieve; «major» indica la forma grave della β-talassemia omozigote. Non so come sia stato detto a lezione, ma il quadro corretto è questo.",
  src=BI)

q("u1205-251", C, "l", "92", "Da quanti filamenti di emoglobina è formata la fibra rigida che si forma negli eritrociti con HbS?", [
  "2", "4", "7", "10", "14"], 4,
  "Le molecole di HbS deossi si associano in filamenti grazie all'interazione tra la Val6 di una molecola e la tasca idrofobica di un'altra; 14 filamenti si uniscono in fibre rigide che deformano l'eritrocita.",
  src=BI)

q("u1205-252", C, "h", "93", "Secondo gli studi recenti citati nella sbobina, quale meccanismo contribuisce alla protezione dalla malaria grave data da HbS e HbC?", [
  "Impediscono al plasmodio di entrare nell'eritrocita, perché bloccano EMP1",
  "Disturbano il rimodellamento dell'actina usato da EMP1 per l'adesione",
  "Alzano il pH dell'eritrocita infettato e bloccano il metabolismo del plasmodio",
  "Ossidano il ferro dell'eme a Fe³⁺, una forma tossica per il plasmodio",
  "Aumentano la sintesi di HbF, che il plasmodio non riesce a digerire",
  ], 1,
  "Il plasmodio, con la proteina EMP1, rimodella l'actina dell'eritrocita e lo fa aderire alle pareti dei capillari. HbS e HbC, polimerizzando, interferiscono con questo rimodellamento: meno adesione e più eliminazione da parte della milza. Il plasmodio abbassa, non alza, il pH dell'eritrocita.",
  src=BI)

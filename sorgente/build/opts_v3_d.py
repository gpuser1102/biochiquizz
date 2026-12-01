"""Revisione 2026-12-01: controllo di qualità di tutta la banca contro Lehninger/Stryer.
EDIT = correzioni di testo (domanda, opzione giusta, why, note) a ID invariato; PATCH = distrattori sostituiti."""

FIX = {}

PATCH = {
    # «Vitamina D3» era difendibile: il calcitriolo è un secosteroide con recettore nucleare
    "bi6-01": {"Vitamina D3": "Progesterone"},
    # GLUT4 trasporta poco il fruttosio: due risposte giuste
    "h2i-06": {"GLUT4": "GLUT5"},
    # nell'uomo anche la carbossilazione dell'AIR non usa ATP: due risposte giuste
    "u1129-202": {"La carbossilazione dell'aminoimidazolo ribonucleotide (AIR) da parte della carbossilasi":
                  "La sintesi del PRPP dal ribosio 5-fosfato da parte della PRPP sintetasi"},
    # gli YAC portano centinaia di kb: anche lo YAC sarebbe stato giusto
    "u1124-026": {"Un YAC, che veicola fino a 150 kbp": "Un vettore virale AAV, che veicola fino a 5 kbp"},
    # gli epimeri possono differire anche al carbonio che definisce la serie D/L
    "u1119-059": {"Stereoisomeri che differiscono solo per la configurazione del penultimo carbonio, quello che definisce la serie D/L":
                  "Stereoisomeri che differiscono per la configurazione di tutti i carboni chirali tranne uno"},
}

EDIT = {
    "m4s-06": dict(
        q="Quanti legami fosfoanidridici si scindono per formare l'UDP-glucosio dal glucosio 1-P, contando anche l'idrolisi del pirofosfato?",
        why="UTP + glucosio 1-P → UDP-glucosio + PPi scinde un legame; l'idrolisi del PPi in 2 Pi ne scinde un secondo e rende la reazione irreversibile. Per rigenerare l'UTP dall'UDP liberato dalla sintasi la cellula spenderà poi un ATP, ma questo non fa parte della formazione dell'UDP-glucosio."),
    "h3k-05": dict(
        correct="Stessi coenzimi ed E3 identico; diversi E1 ed E2; solo la PDH è fosforilata",
        why="Coenzimi: TPP, lipoato, CoA, FAD, NAD⁺. La PDH è regolata da PDH chinasi e PDH fosfatasi; l'α-KGDH non è regolata per fosforilazione ma è inibita dai suoi prodotti (succinil-CoA, NADH)."),
    "h5f-04": dict(
        q="Dopo un digiuno notturno il glucosio circolante è tutto di produzione endogena. Quali organi lo producono, e in che proporzione?",
        why="Serve la glucosio 6-fosfatasi, presente in fegato e rene. Nel digiuno prolungato il contributo del rene cresce molto (fino a quasi la metà, non è nelle sbobine: Lehninger)."),
    "u1117-090": dict(
        why="Nella prima dimensione non si usa SDS, che coprirebbe le cariche proprie della proteina: la proteina deve conservare la sua carica intrinseca per fermarsi al suo pI. Poi l'SDS-PAGE la separa per massa."),
    "bfa10-06": dict(
        why="Come Ara-CTP compete con il dCTP: la DNA polimerasi non distingue l'arabinosio dal deossiribosio e lo incorpora, e il DNA che ne risulta blocca l'allungamento e la replicazione."),
    "h2i-06": dict(
        why="Secondo la sbobina il fruttosio entra nel fegato con GLUT2, non con GLUT1. Non è nelle sbobine, ma il trasportatore specifico del fruttosio nell'intestino è GLUT5 (Lehninger), mentre GLUT4 lo trasporta poco."),
    "h1o-07": dict(
        correct="Il carbossile ha pKa ≈ 2,5: a pH 7,4 è quasi tutto deprotonato"),
    "b4p-08": dict(
        q="Quali proteine regolate dalla PKB, coinvolte in proliferazione e sopravvivenza, cita la sbobina?",
        why="fos e jun sono a valle della MAP chinasi. Non è nelle sbobine, ma Bad è pro-apoptotica: la PKB la fosforila e la inattiva, favorendo la sopravvivenza (Lehninger)."),
    "bvi7-01": dict(
        why="Sono circa 120 milioni per retina; i coni, per i colori, circa 6 milioni (Stryer)."),
    "m9s-14": dict(
        why="Il blocco fa accumulare i precursori a monte, che vengono deviati verso gli androgeni. Il calo del cortisolo toglie il feedback negativo: l'ACTH sale e la corticale diventa iperplastica."),
    "bp8-09": dict(
        why="Secondo la lezione ~5 ATP fino all'IMP + 2 equivalenti per IMP → GMP. Non è nelle sbobine, ma nell'uomo la carbossilazione dell'AIR non consuma ATP: lo usano GAR sintetasi, FGAM sintetasi, AIR sintetasi e SAICAR sintetasi, più la sintesi del PRPP (Lehninger). Con il salvataggio: 0 ATP."),
    "bf8-07": dict(
        correct="Usa NADPH nell'enzima umano; la reazione è irreversibile",
        why="L'enzima contiene FAD legato e riduce il metilene a metile in modo irreversibile: il metil-THF può solo cedere il metile all'omocisteina. L'enzima umano usa NADPH; il Lehninger nella figura dei folati scrive NADH.",
        note="Sbobina di Biologia molecolare, lezione 8: la conversione metilene → metenile è attribuita a una «metenil THF reduttasi che utilizza NADP»; è la metilen-THF deidrogenasi. Sul donatore della reduttasi (NADH nella lezione 8, NADPH in Biochimica II, p. 266) le due sbobine si possono considerare entrambe accettabili."),
    "u1129-202": dict(
        why="Usano ATP l'aggiunta della glicina (GAR sintetasi), l'ammino della glutammina (FGAM sintetasi), la chiusura dell'anello imidazolico (AIR sintetasi) e l'aggiunta dell'aspartato (SAICAR sintetasi); anche la sintesi del PRPP consuma ATP. Non è nelle sbobine, ma nell'uomo la carbossilazione dell'AIR usa direttamente la CO₂ senza ATP (Lehninger). L'ultima chiusura, che forma l'IMP, non lo richiede."),
    "u1127-134": dict(
        why="Piante e batteri sintetizzano l'acido p-amminobenzoico e lo incorporano nel folato; noi non abbiamo questa via. Per questo i sulfamidici, analoghi del PABA che inibiscono la diidropteroato sintasi batterica, non colpiscono le nostre cellule."),
    "yb2c-04": dict(
        why="I muscarinici pari (M2, M4) inibiscono l'adenilato ciclasi; i dispari (M1, M3, M5) usano i fosfoinositidi. Attivato M2, la Gαi inibisce l'adenilato ciclasi e il dimero βγ liberato apre i canali del K⁺ (GIRK), iperpolarizzando la cellula (non è nelle sbobine, Lehninger)."),
    "u1127-304": dict(
        correct="Con un cluster Fe-S che, con la SAM, forma un radicale glicilico",
        why="La classe I usa l'O₂ e il centro diferrico di R2 per formare il radicale tirosilico. Negli anaerobi stretti (classe III) un cluster Fe-S con la SAM forma un radicale glicilico (non è nelle sbobine, Lehninger).",
        note="Appunti di Biologia molecolare 2023/24, p. 85: tra le RNR che funzionano senza ossigeno mettono anche quelle con un centro binucleare a manganese; in realtà le RNR a manganese (classe Ib) usano comunque l'O₂ per generare il radicale tirosilico."),
    "u1124-026": dict(
        why="200 kb supera la capienza di cosmidi, fago λ, plasmidi e vettori AAV: serve un cromosoma artificiale batterico (BAC). Anche uno YAC andrebbe bene, ma non è tra le opzioni.",
        note="Sbobina di Biochimica I, p. 261: dà agli YAC una capienza di 150 kbp; in realtà accolgono da circa 100 kb fino a oltre 1 Mb (Lehninger)."),
    "u1124-004": dict(
        why="Plasmidi fino a 10 kbp, fago λ fino a 21 kbp, cosmidi 32–45 kbp, BAC 100–300 kbp, YAC da circa 100 kb fino a oltre 1 Mb.",
        note="Sbobina di Biochimica I, p. 261: dà agli YAC una capienza di 150 kbp; in realtà accolgono da circa 100 kb fino a oltre 1 Mb (Lehninger)."),
    "u1119-059": dict(
        correct="Stereoisomeri che differiscono per la configurazione di un solo carbonio chirale",
        why="Esempio: glucosio e galattosio, che differiscono solo al C4. Le forme cicliche che differiscono al carbonio anomerico si chiamano anomeri."),
    "u1119-008": dict(
        correct="Alla polineurite si aggiungono edema diffuso e insufficienza cardiaca",
        why="Beriberi secco: polineurite periferica cronica. Umido: polineurite + edema e scompenso cardiaco (la forma «del cuore», come dice anche la sbobina di Biochimica II). È tipico di chi mangia riso brillato, privato della cuticola che contiene la B1.",
        note="Sbobina di Biochimica I, p. 157: per il beriberi umido scrive «insufficienza respiratoria»; la forma umida è quella cardiovascolare, con scompenso cardiaco (Lehninger; anche Biochimica II la chiama il beriberi «del cuore»)."),
    "m8l-08": dict(
        q="Perché l'ambiente acido favorisce il rilascio delle LDL dal loro recettore dopo l'endocitosi?",
        opts=[
            "A pH acido il recettore si protona, cambia conformazione e perde l'ApoB-100",
            "A pH acido l'ApoB-100 si denatura e il colesterolo si stacca dal recettore",
            "A pH acido si attiva l'ACAT, che esterifica il colesterolo e lo stacca dal recettore",
            "A pH acido il recettore viene fosforilato e perde l'affinità per l'ApoE",
            "A pH acido le lisine dell'ApoB-100 si deprotonano e respingono il recettore",
        ],
        why="Il recettore si stacca già nell'endosoma (pH ~5–6) e torna in membrana; la LDL prosegue verso il lisosoma ed è degradata.",
        note="Sbobina di Biochimica II, p. 236: dice che il distacco avviene nel lisosoma a pH 4 per protonazione di aspartati del recettore. Il distacco avviene nell'endosoma, che è meno acido; secondo lo Stryer sono le istidine protonate del recettore a spostare la LDL dai siti di legame."),
    "m8v-13": dict(
        why="La melatonina si forma per acetilazione e metilazione (SAM); in periferia la serotonina è prodotta soprattutto dalle cellule enterocromaffini intestinali (le piastrine la captano e la immagazzinano); l'istamina deriva dall'istidina."),
    "m9a-07": dict(
        q="Secondo la sbobina, quale via di segnalazione usano i fattori di rilascio ipotalamici per liberare gli ormoni ipofisari?",
        why="Vale soprattutto per TRH e GnRH. Non è nelle sbobine, ma CRH e GHRH agiscono soprattutto tramite Gs e cAMP."),
    "m9k-02": dict(
        why="Leptina e insulina inibiscono i neuroni che producono neuropeptide Y e stimolano quelli che producono POMC (e quindi α-MSH, che dà sazietà)."),
    "m9k-05": dict(
        why="Stimolano i neuroni POMC (α-MSH, sazietà) e, in parallelo, inibiscono quelli che producono il neuropeptide Y."),
    "m9k-09": dict(
        correct="Più trigliceridi → leptina → arcuato → più α-MSH e meno neuropeptide Y"),
    "m8s-05": dict(
        why="Nel muscolo la GDH ha un'attività molto bassa: l'NH₄⁺ in pratica non viene liberato e l'azoto esce come alanina (e glutammina). La sbobina avverte che le figure su questo sono sbagliate."),
    "u1125-030": dict(
        why="L'ANP attivo ha 28 amminoacidi e deriva per taglio da un proormone più lungo (126 aa, Lehninger); due cisteine formano un ponte disolfuro che chiude l'anello."),
    "m1a-14": dict(
        why="La fosfatemia normale nell'adulto è circa 2,5–4,5 mg/dl: l'opzione giusta cade in questo intervallo."),
    "m3r-03": dict(
        why="In ipossia HIF sostituisce la subunità COX4-1 con COX4-2, che rende il complesso IV più efficiente con poco ossigeno e riduce la produzione di radicali."),
}

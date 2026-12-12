"""Giro 2026-12-12, blocco 1 – Biochimica I, pagine e argomenti meno coperti: fondamenti di chimica,
acqua e metabolismo (pp. 6–10), misfolding e struttura quaternaria (pp. 63–68), emoglobina S (p. 91),
purificazione (pp. 95–101), classificazione degli enzimi e cinetica (pp. 110–119), coenzimi
(pp. 161–167), coagulazione (pp. 169–179), lipidi e membrane (pp. 198–216), lipoproteine
(pp. 222–223), duplicazione, trascrizione e controllo dell'espressione (pp. 235–247),
RNA catalitici (pp. 255–257), clonaggio (p. 260)."""
from bank_common import q as _q

BI, BII, BM = "Biochimica I", "Biochimica II", "Biologia molecolare"


def q(*a, src=BI, **k):
    _q(*a, src=src, **k)


# ── Fondamenti di chimica (pp. 6–8) ───────────────────────────────────────
C = "d1-chimica"

q("u1212-001", C, "m", "6", "Perché, secondo la sbobina, idrogeno, ossigeno, azoto e carbonio sono così adatti a costruire le biomolecole?", [
  "Sono i più pesanti tra gli elementi leggeri e formano soprattutto legami ionici",
  "Sono presenti solo in tracce, ma sono indispensabili per la funzione degli enzimi",
  "Sono leggeri, formano 1, 2, 3 e 4 legami e danno legami tra i più forti",
  "Formano tutti quattro legami covalenti, come il carbonio, e ruotano liberamente",
  "Sono gli unici elementi capaci di coordinare i metalli nei siti attivi",
  ], 2,
  "Sono gli elementi più leggeri e formano rispettivamente uno, due, tre e quattro legami; in genere gli elementi più leggeri formano i legami più forti. Insieme sono il 99% della massa della maggior parte delle cellule.")

q("u1212-002", C, "f", "6", "Che cosa distingue un doppio legame C=C da un legame singolo C–C?", [
  "È più lungo e permette una rotazione libera intorno al suo asse",
  "È più corto e permette una rotazione libera intorno al suo asse",
  "È più lungo e impedisce del tutto la formazione di isomeri cis-trans",
  "Ha la stessa lunghezza, ma è molto più debole del legame singolo",
  "È più corto e limita la rotazione intorno al suo asse",
  ], 4,
  "Il doppio legame è più corto del singolo e consente solo una rotazione limitata: per questo dà isomeri geometrici cis-trans, come acido maleico e fumarico.")

q("u1212-003", C, "l", "8", "Secondo l'ordine di priorità dei sostituenti usato nel sistema R,S riportato nella sbobina, quale di questi gruppi ha la priorità più alta?", [
  "–NH₂",
  "–OH",
  "–COOH",
  "–CHO",
  "–CH₂OH",
  ], 1,
  "L'ordine è –OCH₃ > –OH > –NH₂ > –COOH > –CHO > –CH₂OH > –CH₃ > –H: conta prima il numero atomico dell'atomo legato al centro chirale (O > N > C). Fra i gruppi legati con un carbonio vince quello con più ossigeni.")

# ── Acqua (p. 9) ──────────────────────────────────────────────────────────
C = "d1-acqua"

q("u1212-004", C, "f", "9", "Come si chiamano le strutture stabili che i composti anfipatici assumono in acqua, con le parti apolari raccolte all'interno?", [
  "Clatrati",
  "Chelati",
  "Emiacetali",
  "Micelle",
  "Zwitterioni",
  ], 3,
  "In acqua i composti anfipatici formano micelle, tenute insieme dalle interazioni idrofobiche tra le regioni apolari. I clatrati sono invece le gabbie ordinate di acqua attorno a un soluto apolare.")

# ── Metabolismo (p. 10) ───────────────────────────────────────────────────
C = "d1-metabolismo"

q("u1212-005", C, "f", "10", "Dove si collocano, come molecole di riserva, i lipidi nell'organismo?", [
  "Nel fegato, sotto forma di glicogeno",
  "Nel tessuto adiposo",
  "Nel muscolo, legati alla mioglobina",
  "Nel plasma, legati all'albumina",
  "Nelle membrane di tutte le cellule",
  ], 1,
  "I lipidi di riserva si accumulano nel tessuto adiposo; il glucosio invece si deposita come glicogeno soprattutto in fegato e muscolo.")

# ── Misfolding (p. 63) ────────────────────────────────────────────────────
C = "d3-folding"

q("u1212-006", C, "f", "63", "Che cosa succede alla proteina prionica quando cambia ripiegamento?", [
  "Da prevalentemente α-elicoidale forma strutture piatte a foglietti β",
  "Da prevalentemente a foglietti β diventa una struttura tutta ad α-elica",
  "Perde i ponti disolfuro e viene secreta fuori dalla cellula",
  "Lega l'eme e diventa una proteina che trasporta ossigeno",
  "Viene glicosilata e indirizzata subito ai lisosomi",
  ], 0,
  "La proteina prionica è normalmente molto elicoidale, con due piccoli filamenti β; per mutazioni o variazioni delle condizioni cellulari forma strutture piatte di filamenti β che oligomerizzano.")

q("u1212-007", C, "m", "63", "Dove si trovano gli aggregati che derivano dalle proteine misfoldate non eliminate?", [
  "Solo nel nucleo, come corpi di inclusione legati alla cromatina",
  "Solo nella matrice mitocondriale, dove bloccano la catena respiratoria",
  "Solo nel lume del reticolo endoplasmatico, senza mai uscirne",
  "Fuori dalle cellule come placche senili, o dentro come inclusioni",
  "Solo nel plasma, legati all'albumina e alle lipoproteine",
  ], 3,
  "Gli oligomeri a foglietti β crescono in fibrille e poi in aggregati più grandi, che si trovano all'esterno delle cellule (placche senili) o all'interno (inclusioni intracitoplasmatiche), con danno e morte cellulare.")

q("u1212-008", C, "a", "63", "Che cosa permette di riconoscere le proteine misfoldate da marcare con ubiquitina?", [
  "Espongono regioni idrofobiche che nella forma nativa sono nascoste",
  "Hanno perso tutti i ponti disolfuro e le cisteine sono libere",
  "Sono state fosforilate in modo anomalo dalle chinasi del reticolo endoplasmatico",
  "Hanno una sequenza N-terminale di sei istidine consecutive",
  "Hanno perso il gruppo prostetico e restano senza cofattore",
  ], 0,
  "Le proteine malripiegate espongono regioni idrofobiche, normalmente sepolte nel nucleo della proteina nativa: è questo il segnale che porta alla marcatura con ubiquitina e alla degradazione (proteasoma o autofagia). Nella sbobina è l'ubiquitina stessa a «riconoscere» la proteina; in realtà il riconoscimento lo fanno chaperoni e ubiquitina ligasi (non è nelle sbobine, Lehninger).")

# ── Struttura quaternaria (pp. 65–68) ─────────────────────────────────────
C = "d3-quaternaria"

q("u1212-009", C, "m", "65", "Che cosa caratterizza un'associazione eterologa tra subunità?", [
  "Due subunità si affacciano con la stessa superficie, in modo complementare",
  "Ogni subunità si associa alla successiva traslando lungo un asse, a catena",
  "Le subunità sono disposte come immagini speculari l'una dell'altra",
  "Le subunità sono tenute insieme esclusivamente da ponti disolfuro",
  "Le subunità sono di tipo diverso, come le catene α e β dell'emoglobina",
  ], 1,
  "Nell'associazione eterologa ogni catena si associa all'altra traslando lungo un asse immaginario, come una concatenazione (se si chiude dà una struttura ciclica). Affacciarsi con la stessa superficie è l'associazione isologa; subunità diverse definiscono un etero-oligomero, che è un'altra cosa.")

q("u1212-010", C, "a", "68", "Nell'emoglobina, perché i dimeri α1β1 e α2β2 vengono chiamati protomeri?", [
  "Perché α1 e β1 sono codificate dallo stesso gene e tradotte insieme",
  "Perché sono uniti da ponti disolfuro e non si separano mai in soluzione",
  "Perché ciascuno dei due dimeri lega da solo quattro molecole di ossigeno",
  "Perché α e β sono identiche e il tetramero è in realtà un omo-oligomero",
  "Perché α1β1 è così compatto da fare da unità ripetuta del tetramero",
  ], 4,
  "L'associazione tra α1 e β1 (e tra α2 e β2) è talmente compatta che ogni dimero si comporta come unità strutturale ripetuta: il tetramero è formato da due protomeri αβ. α e β sono codificate da geni diversi (cromosomi 16 e 11) e non ci sono ponti disolfuro tra le subunità.")

# ── Mutazioni dell'emoglobina (p. 91) ─────────────────────────────────────
C = "d4-mutazioni"

q("u1212-011", C, "m", "91", "Perché gli eritrociti con emoglobina S vanno incontro più facilmente a emolisi?", [
  "L'HbS ossida il ferro a Fe³⁺ e libera l'eme nella membrana",
  "L'HbS lega troppo 2,3-BPG e acidifica il citosol dell'eritrocita",
  "Le fibre di HbS li rendono allungati, rigidi e poco flessibili",
  "Perdono la glicolisi e non riescono più a produrre ATP",
  "La milza non li riconosce e restano in circolo troppo a lungo",
  ], 2,
  "La polimerizzazione dell'HbS deossi forma fibre bastoncellari: le cellule diventano falciformi, rigide e meno flessibili, quindi si rompono più facilmente e ostruiscono i capillari.")

# ── Purificazione (pp. 95–101) ────────────────────────────────────────────
C = "d5-purificazione"

q("u1212-012", C, "h", "95", "Per purificare un enzima hai due protocolli: A ha 2 passaggi con resa del 40% ciascuno, B ha 4 passaggi con resa dell'80% ciascuno. Quale recupera più enzima rispetto all'estratto iniziale?", [
  "A, perché ha meno passaggi e quindi perde meno proteina (circa 80%)",
  "A, perché recupera circa il 16%, contro il 20% scarso di B",
  "Sono equivalenti: entrambi recuperano circa il 32% dell'enzima",
  "B, che recupera circa il 41%, contro circa il 16% di A",
  "B, perché le rese dei passaggi si sommano e arrivano al 100%",
  ], 3,
  "Le rese dei singoli passaggi si moltiplicano: A = 0,4 × 0,4 = 0,16 (16%); B = 0,8⁴ ≈ 0,41 (41%). Contano sia il numero di passaggi sia la resa di ciascuno, e a ogni passaggio una parte della proteina si perde.")

q("u1212-013", C, "a", "99", "In una dialisi, la sacca di cellulosa con proteina e sali è immersa in un tampone. Qual è la situazione all'equilibrio?", [
  "Proteina e sali raggiungono la stessa concentrazione dentro e fuori dalla sacca",
  "Tutto il sale è uscito dalla sacca e la proteina è rimasta dentro",
  "La proteina è uscita dalla sacca e i sali sono rimasti dentro",
  "I piccoli ioni si equilibrano tra dentro e fuori; la proteina resta dentro",
  "La proteina precipita nella sacca, perché ha perso tutta l'acqua",
  ], 3,
  "La membrana di cellulosa lascia passare acqua e piccoli ioni ma non le proteine: i sali escono finché la loro concentrazione non è uguale dentro e fuori. Per toglierne di più bisogna cambiare il tampone esterno.")

q("u1212-014", C, "a", "101", "Perché il punto isoelettrico di una proteina non si può calcolare con precisione usando i pK degli amminoacidi liberi?", [
  "Perché nelle proteine solo le estremità N- e C-terminali restano davvero ionizzabili",
  "Perché i legami peptidici portano cariche che cambiano con il pH",
  "Perché le catene laterali acide perdono la carica quando sono nella proteina",
  "Perché il punto isoelettrico dipende solo dal numero di istidine presenti",
  "Perché nella proteina ripiegata il contesto modifica i pK delle catene laterali",
  ], 4,
  "Nella proteina ripiegata le catene laterali ionizzabili risentono dell'ambiente (residui vicini, idrofobicità, cariche): i loro pK si spostano. Così nella ribonucleasi il pI risulta più basso di quanto ci si aspetterebbe dal pK delle lisine libere.")

# ── Classificazione degli enzimi (pp. 110–112) ───────────────────────────
C = "d6-classificazione"

q("u1212-015", C, "l", "110–111", "L'alcol deidrogenasi (EC 1.1.1.1) ossida un gruppo alcolico usando NAD⁺. Un enzima che ossida un gruppo alcolico usando come accettore l'O₂ avrebbe un codice che inizia con:", [
  "EC 1.1.1",
  "EC 1.1.2",
  "EC 1.1.3",
  "EC 1.3.3",
  "EC 4.1.1",
  ], 2,
  "Classe 1 = ossidoreduttasi; sottoclasse 1 = agisce su gruppi alcolici; la sotto-sottoclasse indica l'accettore: 1 = NAD(P)⁺, 2 = citocromo, 3 = ossigeno. Un esempio è la glucosio ossidasi, EC 1.1.3.4 (non è nelle sbobine).",
  note="Sbobina di Biochimica I, p. 111: per la lattato deidrogenasi (EC 1.1.1.27) c'è scritto «NAD dipendente, quindi sotto-sottoclasse 2»; la versione corretta è sotto-sottoclasse 1, come per l'alcol deidrogenasi: il terzo numero 1 indica proprio NAD(P)⁺ come accettore (nomenclatura EC).")

q("u1212-016", C, "f", "112", "Quale classe di enzimi trasforma tipicamente un solo reagente in un solo prodotto?", [
  "Liasi",
  "Ligasi",
  "Isomerasi",
  "Idrolasi",
  "Ossidoreduttasi",
  ], 2,
  "Le isomerasi spostano un gruppo all'interno della stessa molecola: da un reagente si ottiene un prodotto. Le liasi da un substrato danno due prodotti; idrolasi e ossidoreduttasi lavorano con due substrati; le ligasi con tre (uno è l'ATP).")

q("u1212-017", C, "m", "112", "Perché, secondo la sbobina, l'attività degli enzimi nella cellula può essere regolata?", [
  "Perché la cellula è sempre all'equilibrio e gli enzimi lo spostano secondo le necessità",
  "Perché gli enzimi cambiano il ΔG delle reazioni che catalizzano",
  "Perché la cellula può aumentare la temperatura dove serve",
  "Perché la cellula, scambiando materia con l'ambiente, è lontana dall'equilibrio",
  "Perché gli enzimi vengono consumati e risintetizzati a ogni reazione",
  ], 3,
  "La cellula scambia continuamente materia con l'ambiente e non raggiunge mai l'equilibrio: per questo compie lavoro e le sue reazioni possono essere regolate. Gli enzimi non cambiano il ΔG e non vengono consumati; la temperatura resta costante.")

q("u1212-018", C, "a", "112", "L'ureasi catalizza urea + H₂O → CO₂ + 2 NH₃. A quale classe appartiene e perché?", [
  "Liasi, perché scinde un legame C–N senza usare l'acqua",
  "Idrolasi, perché uno dei due substrati è sempre l'acqua",
  "Ligasi, perché forma nuovi legami consumando ATP",
  "Trasferasi, perché sposta un gruppo amminico su un accettore",
  "Ossidoreduttasi, perché ossida il carbonio dell'urea a CO₂",
  ], 1,
  "L'ureasi è un'idrolasi (EC 3): scinde un legame usando una molecola d'acqua, e da due reagenti si ottengono due prodotti, uno dei quali contiene l'acqua di partenza. Le liasi rompono legami senza acqua; il carbonio dell'urea non cambia stato di ossidazione.")

q("u1212-019", C, "m", "112", "Come si presenta di solito, secondo la sbobina, la reazione catalizzata da una ligasi?", [
  "Un reagente dà un prodotto, perché cambia solo l'isomeria",
  "Un reagente dà due prodotti, senza consumo di ATP",
  "Due reagenti danno due prodotti, uno dei quali è sempre l'acqua",
  "Tre reagenti, uno dei quali è l'ATP, danno tre prodotti",
  "Due reagenti danno un prodotto, e l'ATP non è coinvolto",
  ], 3,
  "Nelle ligasi si forma un nuovo legame tra carbonio e altri elementi usando l'energia dell'ATP, idrolizzato ad ADP e Pi: A + B + ATP → A–B + ADP + Pi, cioè tre reagenti e tre prodotti.")

# ── Cinetica (p. 119) ─────────────────────────────────────────────────────
C = "d6-cinetica"

q("u1212-020", C, "a", "119", "Per la reazione A + B → P vale v = k[A][B]. Che cosa succede alla velocità se si raddoppiano sia [A] sia [B]?", [
  "Raddoppia",
  "Resta uguale",
  "Si dimezza",
  "Aumenta di otto volte",
  "Quadruplica",
  ], 4,
  "È una reazione di secondo ordine: la velocità è proporzionale al prodotto delle due concentrazioni, quindi 2 × 2 = 4 volte. Raddoppiando una sola delle due la velocità raddoppia.")

# ── Coenzimi (pp. 161–167) ────────────────────────────────────────────────
C = "d7-coenzimi"

q("u1212-021", C, "f", "161", "Che tipo di anello contiene la piridossina (vitamina B6), da cui deriva il piridossal fosfato?", [
  "Pirimidinico",
  "Pteridinico",
  "Piridinico",
  "Imidazolico",
  "Tiazolico",
  ], 2,
  "La piridossina ha un anello piridinico con l'azoto protonato, un metile, un OH e due –CH₂OH. L'anello pteridinico è del folato, il tiazolico della tiamina.",
  note="Sbobina di Biochimica I, p. 161: c'è scritto «La piridossina ha un anello pirimidinico»; la versione corretta è anello piridinico (un solo azoto), da cui il nome piridossina (Lehninger).")

q("u1212-022", C, "l", "164", "Quante molecole di NADPH usa la diidrofolato reduttasi per trasformare l'acido folico in tetraidrofolato?", [
  "Nessuna: usa FADH₂",
  "Una",
  "Tre",
  "Quattro",
  "Due",
  ], 4,
  "La diidrofolato reduttasi interviene in due passaggi consecutivi (folato → diidrofolato → tetraidrofolato), ciascuno con un NADPH come donatore di elettroni: in tutto entrano quattro idrogeni.")

q("u1212-023", C, "a", "166", "A quali sintesi servono soprattutto il metilen-THF e il metenil-THF?", [
  "Il metilen-THF alla sintesi della metionina, il metenil-THF a quella della serina",
  "Il metilen-THF alla sintesi del dTMP dal dUMP, il metenil-THF alle basi puriniche",
  "Entrambi alla rimetilazione dell'omocisteina, insieme alla vitamina B12",
  "Il metilen-THF alle basi puriniche, il metenil-THF alla timina",
  "Entrambi alle carbossilazioni ATP-dipendenti, come la biotina",
  ], 1,
  "Il metilen-THF dona il metilene (che viene ridotto a metile) per formare il dTMP dal dUMP; il metenil-THF (attraverso il formil-THF) serve alla sintesi delle purine. Per questo gli antifolici rallentano la proliferazione cellulare.",
  note="Sbobina di Biochimica I, p. 166: c'è scritto che il metilen-THF interviene «nella metilazione dell'uridina monofosfato»; la versione corretta è che il substrato della timidilato sintasi è la deossiuridina monofosfato (dUMP), che diventa dTMP (Lehninger).")

q("u1212-024", C, "h", "167", "Un paziente operato di gastrectomia totale sviluppa, dopo alcuni anni, un'anemia con cellule del midollo ingrandite che non riescono a dividersi. Qual è il meccanismo?", [
  "Manca il fattore intrinseco delle cellule parietali e la B12 non si assorbe nell'ileo",
  "Manca la pepsina, quindi non si digeriscono le proteine che contengono cobalto",
  "Manca l'acido cloridrico dello stomaco, quindi non si assorbe più l'acido folico nel digiuno",
  "Manca la gastrina, che stimola il midollo osseo a produrre globuli rossi",
  "Manca il fattore intrinseco, che serve ad assorbire il ferro nel duodeno",
  ], 0,
  "Il fattore intrinseco è una glicoproteina delle cellule parietali dello stomaco: il complesso fattore intrinseco–B12 viene assorbito nell'ileo. Senza stomaco la B12 non si assorbe e, esaurite le riserve epatiche (per questo passano anni, non è nelle sbobine), compare un'anemia megaloblastica.")

# ── Coagulazione (pp. 169–179) ────────────────────────────────────────────
C = "d8-cascata"

q("u1212-025", C, "f", "169", "Che cosa forma il coagulo rosso, che segue il tappo piastrinico?", [
  "Le piastrine aggregate, che si legano al collagene",
  "I filamenti di fibrina, che intrappolano le cellule più grandi",
  "Il fattore di von Willebrand, che lega i globuli rossi al collagene",
  "I globuli rossi, che si impilano per la vasocostrizione",
  "La plasmina, che lega tra loro le molecole di fibrinogeno",
  ], 1,
  "Dopo la vasocostrizione e il coagulo bianco (piastrine), si formano filamenti di fibrina che intrappolano le cellule più grandi, come i globuli rossi, formando una fitta rete: il coagulo rosso.")

q("u1212-026", C, "l", "172", "Quale abbinamento tra agonista piastrinico e suo recettore è corretto secondo la sbobina?", [
  "Trombina – P2Y12",
  "Collagene – GP IIb-IIIa",
  "Adrenalina – PAR1/PAR4",
  "Fibrinogeno – GP Ia-IIa",
  "ADP – P2Y12",
  ], 4,
  "L'ADP agisce sul recettore P2Y12 (bersaglio delle tienopiridine), la trombina su PAR1/PAR4, l'adrenalina sul recettore α2, il collagene su GP Ia-IIa; il fibrinogeno lega la GP IIb-IIIa e permette l'aggregazione.")

q("u1212-027", C, "h", "175", "Un paziente con malattia di von Willebrand di tipo 3, quasi senza vWF, ha anche bassi livelli di fattore VIII e sanguinamenti simili all'emofilia. Perché?", [
  "Il vWF serve ad attivare il fattore XIII, che a sua volta attiva per proteolisi il fattore VIII",
  "Il vWF è il precursore da cui, per proteolisi, si forma il fattore VIII",
  "Il gene del vWF e quello del fattore VIII sono lo stesso gene sul cromosoma 12",
  "Senza vWF le piastrine non rilasciano il fattore VIII, che è solo piastrinico",
  "Il vWF viaggia legato al fattore VIII e lo protegge: senza vWF il VIII si degrada",
  ], 4,
  "Il fattore di von Willebrand trasporta e stabilizza il fattore VIII (antiemofilico A) nel plasma: se il vWF manca, il VIII viene degradato rapidamente e si aggiunge un difetto della cascata a quello dell'adesione piastrinica (la conseguenza sul VIII non è nelle sbobine, Lehninger/Robbins).",
  note="Sbobina di Biochimica I, p. 175: c'è scritto che il fattore di von Willebrand «viaggia con il fattore XIII (il fattore emofilico)»; la versione corretta è che viaggia con il fattore VIII, il fattore antiemofilico A (Lehninger).")

C = "d8-fibrina"

q("u1212-028", C, "h", "177", "Perché la coagulazione parte subito quando un vaso si lacera, ma non sulla superficie di un endotelio integro?", [
  "L'endotelio integro non espone fattore tissutale, che sta sulle cellule sottostanti",
  "L'endotelio integro produce trombina inattiva, che si attiva solo a contatto con l'aria",
  "Il fattore VII circola solo in forma legata all'endotelio e si stacca solo con la lesione",
  "Il calcio plasmatico è troppo basso per attivare i fattori finché il vaso è integro",
  "Le piastrine producono antitrombina finché non entrano in contatto con il collagene",
  ], 0,
  "Il fattore tissutale è presente sulle cellule dei tessuti ma non su quelle endoteliali: con la lesione viene esposto al sangue, lega il fattore VII e attiva rapidamente la via estrinseca. Così la superficie endoteliale integra resta antitrombotica.")

C = "d8-vitk"

q("u1212-029", C, "f", "179", "A quale gruppo di molecole appartiene la vitamina K, secondo la sbobina?", [
  "Ai derivati del colesterolo, come la vitamina D",
  "Ai derivati di nucleotidi, come il NAD",
  "Ai terpeni, perché ha una componente isoprenica",
  "Agli amminoacidi modificati, come il γ-carbossiglutammato",
  "Ai derivati del glucosio, come l'acido ascorbico",
  ], 2,
  "La vitamina K è liposolubile e ha una catena laterale isoprenica: appartiene alle vitamine terpeniche, come la A e la E. K1 (filochinone) e K2 (menachinone) differiscono proprio per la catena laterale.")

# ── Lipidi e membrane (pp. 198–216) ───────────────────────────────────────
C = "d10-acidigrassi"

q("u1212-030", C, "f", "198", "Quale funzione attribuisce la sbobina ai trigliceridi (triacilgliceroli)?", [
  "Riserva e protezione",
  "Formare il doppio strato delle membrane",
  "Trasportare l'ossigeno nel sangue",
  "Emulsionare i grassi nell'intestino",
  "Fare da recettori per le tossine",
  ], 0,
  "Tra i lipidi contenenti acidi grassi, i trigliceridi (grassi neutri) hanno funzione di riserva e protezione; i lipidi di membrana hanno invece una porzione polare e una apolare. Emulsionare i grassi è compito dei sali biliari.")

C = "d10-membrana"

q("u1212-031", C, "f", "203", "Dove è abbondante la cardiolipina (difosfatidilglicerolo)?", [
  "Nel foglietto esterno della membrana plasmatica",
  "Nella guaina mielinica dei neuroni",
  "Nella membrana interna dei mitocondri",
  "Nella membrana dei lisosomi",
  "Nella sostanza grigia, come i gangliosidi",
  ], 2,
  "La cardiolipina, due acidi fosfatidici uniti da un glicerolo, è abbondante nella membrana interna dei mitocondri. Nella sostanza grigia abbondano i gangliosidi; nella mielina la sfingomielina.")

q("u1212-032", C, "m", "204", "Di quali siti recettoriali fanno parte, secondo la sbobina, i gangliosidi della sostanza grigia?", [
  "Di siti per neurotrasmettitori, ormoni e tossine batteriche",
  "Di siti per l'ossigeno, il monossido di carbonio e il 2,3-BPG",
  "Di siti per le LDL, le HDL e i chilomicroni",
  "Di siti per il glucosio, come i trasportatori GLUT",
  "Di siti per il Ca²⁺ intracellulare, come la calmodulina",
  ], 0,
  "I principali gangliosidi della sostanza grigia sono costituenti di siti recettoriali di membrana per neurotrasmettitori, ormoni e tossine batteriche (per esempio la tossina del colera lega il GM1, non è nelle sbobine).")

q("u1212-033", C, "a", "204", "Perché i gangliosidi hanno una forte carica negativa?", [
  "Per i carbossili dell'oligosaccaride, che a pH neutro sono deprotonati",
  "Perché l'acido grasso è legato alla sfingosina con un legame estere",
  "Perché hanno due gruppi fosfato legati alla ceramide, come la cardiolipina",
  "Per i gruppi solfato sulla catena della sfingosina",
  "Perché il gruppo amminico della sfingosina è sempre deprotonato",
  ], 0,
  "I gangliosidi sono glicosfingolipidi con un oligosaccaride che porta gruppi carbossilici (dell'acido sialico, non nominato nelle sbobine, Lehninger): a pH neutro sono deprotonati e danno la carica negativa. Non contengono fosfato.")

C = "d10-trasporto"

q("u1212-034", C, "f", "210", "Come si chiamano gli enzimi che mediano il passaggio di un fosfolipide da un foglietto all'altro della membrana (flip-flop)?", [
  "Fosfolipasi",
  "Flippasi",
  "Topoisomerasi",
  "Traslocasi del ribosoma",
  "Permeasi",
  ], 1,
  "Il flip-flop spontaneo è lentissimo (circa 10⁹ volte più lento della diffusione laterale), per questo in genere è mediato da enzimi detti flippasi. Le fosfolipasi invece idrolizzano i fosfolipidi.")

q("u1212-035", C, "m", "213", "Quale tipo di pompa di membrana accoppia il trasporto di protoni con la produzione di ATP?", [
  "Il tipo P, come la pompa Na⁺/K⁺",
  "Il tipo V, delle membrane dei vacuoli",
  "Il tipo F, dei fattori di accoppiamento",
  "I canali ionici controllati dal voltaggio",
  "I trasportatori GLUT a diffusione facilitata",
  ], 2,
  "Le pompe di tipo F (fattori di accoppiamento) accoppiano il flusso di protoni alla sintesi di ATP. Quelle di tipo P si fosforilano durante il ciclo (es. Na⁺/K⁺), quelle di tipo V sono vacuolari.")

q("u1212-036", C, "a", "215", "Quale caratteristica dei canali ionici limita la durata del flusso di ioni anche quando lo stimolo che li ha aperti è ancora presente?", [
  "Consumano ATP, e si chiudono quando l'ATP si esaurisce",
  "Si saturano come un enzima, e oltre la Vmax si bloccano",
  "Trasportano gli ioni contro gradiente, finché il gradiente si inverte",
  "Lasciano passare tutti gli ioni, e il flusso si annulla in breve tempo",
  "Sono temporizzati: tornano spontaneamente nello stato chiuso",
  ], 4,
  "I canali ionici esistono in due stati, aperto e chiuso, e non restano sempre aperti ma si convertono spontaneamente nello stato chiuso. Sono molto selettivi, non usano ATP e fanno fluire gli ioni secondo gradiente.")

q("u1212-037", C, "l", "216", "Com'è fatto il recettore nicotinico dell'acetilcolina, secondo la sbobina?", [
  "Da 4 subunità uguali, ciascuna con 6 eliche transmembrana",
  "Da 2 subunità α e 2 subunità β, ciascuna con 12 eliche transmembrana",
  "Da 7 subunità uguali, disposte ad anello come GroES",
  "Da 5 subunità (2 α, β, γ, δ), ciascuna con 4 eliche transmembrana",
  "Da un'unica catena con 12 eliche transmembrana, come i GLUT",
  ], 3,
  "Il recettore è formato da 5 catene (due α, una β, una γ e una δ), ciascuna con 4 eliche transmembrana; il legame dell'acetilcolina fa ruotare le eliche M2 e sposta le leucine che occludono il poro. È esso stesso un canale per il sodio.")

# ── Lipoproteine (pp. 222–223) ────────────────────────────────────────────
C = "d12-lipoproteine"

q("u1212-038", C, "a", "222", "Che cosa sono i residui dei chilomicroni, e dove vanno?", [
  "Chilomicroni ancora pieni di trigliceridi, che vanno al tessuto adiposo",
  "Chilomicroni svuotati di colesterolo, che tornano all'intestino",
  "Frammenti di apoproteine, che vengono eliminati con la bile",
  "Chilomicroni svuotati di trigliceridi ma con colesterolo, che vanno al fegato",
  "Chilomicroni trasformati in HDL, che poi portano il colesterolo ai tessuti periferici",
  ], 3,
  "Nei capillari la lipoproteina lipasi idrolizza i trigliceridi dei chilomicroni; i residui, svuotati di trigliceridi ma ancora con colesterolo, riportano il colesterolo al fegato, che in base a questo regola la propria sintesi di colesterolo.")

q("u1212-039", C, "h", "223", "Un paziente ha un recettore delle LDL che non funziona. Perché il colesterolo nel plasma è alto e le sue cellule continuano a sintetizzarne?", [
  "Le LDL non vengono endocitate: restano nel sangue e le cellule non ricevono il segnale che frena la HMG-CoA reduttasi",
  "Le LDL vengono endocitate ma non degradate, e il colesterolo resta chiuso negli endosomi senza poter uscire nel citosol",
  "Le HDL non possono più raccogliere il colesterolo dai tessuti, che quindi lo rilasciano tutto nel plasma",
  "La lipoproteina lipasi non si attiva, e le VLDL restano piene di trigliceridi e di colesterolo",
  "Il fegato non produce più VLDL, e il colesterolo prodotto si accumula nel plasma in forma libera",
  ], 0,
  "Le LDL vengono riconosciute dai recettori, endocitate e digerite nel lisosoma; ciò che ne deriva regola la sintesi del colesterolo a livello della HMG-CoA reduttasi (bersaglio delle statine). Senza recettore le LDL restano in circolo e la sintesi non viene frenata: è l'ipercolesterolemia familiare (il nome non è nelle sbobine).")

# ── Duplicazione e trascrizione (pp. 235–242) ─────────────────────────────
C = "d13-duplicazione"

q("u1212-040", C, "l", "235", "Che ruolo ha la DNA polimerasi II di E. coli?", [
  "È la principale replicasi del cromosoma batterico",
  "Rimuove i primer di RNA con la sua esonucleasi 5'→3'",
  "Sintetizza i primer di RNA sul filamento in ritardo",
  "Partecipa alla riparazione del DNA danneggiato",
  "Non ha alcuna funzione: è un gene inattivo",
  ], 3,
  "La DNA polimerasi II interviene nella riparazione del DNA (non è nelle sbobine, Lehninger). La replicasi è la polimerasi III; i primer li rimuove la polimerasi I e li sintetizza la primasi.",
  note="Sbobina di Biochimica I, p. 235: c'è scritto che la polimerasi II è «probabilmente un retaggio evolutivo» che «ha accumulato via via delle mutazioni che ne hanno fatto perdere le funzioni»; la versione corretta è che è un enzima funzionante, coinvolto nella riparazione del DNA (Lehninger).")

q("u1212-041", C, "a", "241", "Una mutazione inattiva la DNA polimerasi γ. La duplicazione di quale DNA viene compromessa?", [
  "Del DNA del nucleolo, che codifica gli rRNA",
  "Del DNA mitocondriale",
  "Del filamento guida del DNA nucleare",
  "Del filamento in ritardo del DNA nucleare",
  "Dei telomeri dei cromosomi nucleari",
  ], 1,
  "Tutte le DNA polimerasi eucariotiche sono nucleari tranne la γ, che ha localizzazione mitocondriale e duplica il DNA mitocondriale. La principale polimerasi replicativa nucleare indicata dalla sbobina è la δ.")

C = "d13-trascrizione"

q("u1212-042", C, "m", "242", "Perché la trascrizione non richiede l'intervento di un'elicasi separata, a differenza della duplicazione?", [
  "Perché l'RNA polimerasi trascrive solo DNA già a singolo filamento",
  "Perché il fattore σ svolge tutta la doppia elica prima che la trascrizione inizi",
  "Perché l'RNA polimerasi svolge da sola la doppia elica mentre avanza",
  "Perché le topoisomerasi separano i due filamenti al posto dell'elicasi",
  "Perché i ribonucleotidi si appaiano al DNA anche se resta a doppia elica",
  ], 2,
  "L'RNA polimerasi, batterica ed eucariotica, scorre lungo il DNA svolgendo la doppia elica: ha un'attività elicasica intrinseca. Il fattore σ serve a riconoscere il promotore, non a svolgere tutto il gene.")

# ── Controllo dell'espressione genica (pp. 246–247) ───────────────────────
C = "d13-espressione"

q("u1212-043", C, "m", "246", "Nella regolazione negativa della trascrizione, che cos'è un corepressore?", [
  "Un secondo repressore che si lega all'operatore insieme al primo",
  "Una molecola segnale che, legando il repressore, gli permette di legare il DNA",
  "Una molecola segnale che stacca il repressore dall'operatore",
  "Una proteina che lega l'RNA polimerasi e ne aumenta l'affinità per il promotore",
  "Una sequenza di DNA a monte del promotore che lega il repressore",
  ], 1,
  "Alcuni repressori legano l'operatore solo in presenza di una molecola segnale, il corepressore (es. il triptofano per il repressore trp). Una molecola che invece stacca il repressore è un induttore (es. il lattosio).")

q("u1212-044", C, "h", "246–247", "Un batterio ha un operone con i geni degli enzimi che sintetizzano un amminoacido. Seguendo lo schema della sbobina, quale regolazione è più logica?", [
  "Operone inducibile: l'amminoacido stacca il repressore e accende i geni",
  "Operone inducibile: il substrato iniziale della via lega il repressore e lo attiva",
  "Operone reprimibile: senza amminoacido il repressore lega il DNA e spegne i geni",
  "Nessun repressore: i geni delle vie anaboliche sono sempre accesi con σ70",
  "Operone reprimibile: l'amminoacido fa da corepressore e spegne i geni",
  ], 4,
  "Per le vie anaboliche la molecola segnale è il prodotto finale: se l'amminoacido c'è già, è inutile sintetizzarlo, quindi lega il repressore e gli permette di bloccare la trascrizione (come il triptofano nell'operone trp). Nelle vie cataboliche invece il segnale è il substrato (es. lattosio).")

q("u1212-045", C, "h", "246", "Un attivatore trascrizionale lega l'operatore solo quando ha legato una molecola segnale (coattivatore). Che cosa succede se la molecola segnale manca?", [
  "L'attivatore non lega il DNA e la polimerasi lega poco il promotore: trascrizione bassa",
  "L'attivatore diventa un repressore e blocca del tutto la polimerasi già legata al promotore",
  "L'attivatore lega comunque l'operatore e la trascrizione resta alta",
  "La polimerasi lega l'operatore al posto dell'attivatore e trascrive di più",
  "Il fattore σ viene degradato e la cellula smette di trascrivere ogni gene",
  ], 0,
  "Nella regolazione positiva l'attivatore legato all'operatore aumenta l'affinità della polimerasi per il promotore. Se serve un coattivatore per legare il DNA, in sua assenza l'attivatore resta staccato e la trascrizione resta bassa.")

q("u1212-046", C, "m", "247", "Che vantaggio dà ai batteri l'organizzazione dei geni in operoni, come lac e trp?", [
  "Ogni gene ha il proprio promotore e può essere regolato da solo",
  "Gli mRNA policistronici non hanno bisogno dei ribosomi per essere tradotti in proteine",
  "Gli operoni eliminano gli introni prima della trascrizione",
  "Gli operoni permettono di non usare l'RNA polimerasi per i geni metabolici",
  "I geni di una stessa via sono trascritti in un unico mRNA con lo stesso controllo",
  ], 4,
  "Un operone è una serie di geni per proteine che lavorano insieme nella stessa via (es. β-galattosidasi e permeasi, o i cinque enzimi del triptofano), trascritti dallo stesso promotore in un unico mRNA: si accendono e si spengono tutti insieme.")

# ── RNA catalitici (pp. 255–257) ──────────────────────────────────────────
C = "d13-rna"

q("u1212-047", C, "m", "255", "Che cosa si è scoperto nel 1982, a sostegno dell'ipotesi del mondo a RNA?", [
  "Che alcuni peptidi possono copiare la propria sequenza senza enzimi",
  "Che il DNA può catalizzare la propria duplicazione senza polimerasi",
  "Che alcune molecole di RNA possono catalizzare reazioni chimiche",
  "Che i ribosomi sono fatti solo di proteine, senza RNA",
  "Che l'RNA è più stabile del DNA come archivio dell'informazione",
  ], 2,
  "Nel 1982 si è scoperto che esistono RNA catalitici (ribozimi): l'RNA può sia conservare l'informazione sia catalizzare reazioni, ed è per questo considerato un fossile molecolare.",
  note="Sbobina di Biochimica I, p. 255: c'è scritto che nel 1982 si scoprì che «i polipeptidi possono dirigere la sintesi di copie esatte della loro sequenza»; la versione corretta è che si scoprirono molecole di RNA capaci di catalizzare reazioni (ribozimi), e sono i polinucleotidi, non i polipeptidi, a poter fare da stampo per copie della propria sequenza (Lehninger).")

q("u1212-048", C, "m", "256", "Come molte proteine, di che cosa si servono spesso i ribozimi per catalizzare?", [
  "Di un gruppo eme legato covalentemente alla catena",
  "Di uno ione metallico posizionato nel sito catalitico",
  "Di un residuo di serina reso nucleofilo da un'istidina",
  "Di una molecola di ATP idrolizzata a ogni ciclo",
  "Di un ponte disolfuro che si apre e si richiude",
  ], 1,
  "Molti ribozimi funzionano con un cofattore, per esempio uno ione metallico (spesso Mg²⁺) nel sito catalitico; la loro attività dipende dalla struttura terziaria, come negli enzimi proteici. Serina e istidina sono residui amminoacidici, che l'RNA non ha.")

q("u1212-049", C, "h", "257", "Vuoi progettare un ribozima a testa di martello per spegnere un virus a RNA. Con che cosa deve essere complementare la sua sequenza di riconoscimento?", [
  "Con il DNA a doppio filamento del gene da spegnere, per formare un ibrido DNA-RNA",
  "Con la sequenza amminoacidica della proteina virale bersaglio",
  "Con l'RNA virale da tagliare, che riconosce per appaiamento di basi",
  "Con il promotore del gene, per impedire il legame della RNA polimerasi",
  "Con la TATA box del gene virale, per bloccare la TBP",
  ], 2,
  "Il ribozima a testa di martello riconosce per complementarità di basi l'RNA bersaglio, vi si appaia formando un tratto RNA-RNA e lo taglia in una posizione specifica: è un sistema naturale dei viroidi e dei virus delle piante, usato anche in terapia genica.",
  note="Sbobina di Biochimica I, p. 257: c'è scritto che il ribozima a testa di martello «riconosce per complementarietà di basi il DNA a doppio filamento da tagliare» formando «ibridi DNA-RNA»; la versione corretta è che riconosce e taglia un RNA, appaiandosi a esso (Lehninger).")

# ── Clonaggio (p. 260) ────────────────────────────────────────────────────
C = "d13-clonaggio"

q("u1212-050", C, "h", "260", "Prima di un clonaggio tratti sia il vettore sia l'inserto con una fosfatasi, che toglie i fosfati in 5'. Che cosa succede quando aggiungi la DNA ligasi?", [
  "La ligasi salda lo stesso, perché unisce un 5'-OH a un 3'-fosfato adiacente",
  "La ligasi salda solo il vettore su se stesso, non l'inserto",
  "La ligasi salda tutto, perché usa l'ATP per rifosforilare le estremità",
  "La ligasi non salda nulla, perché le serve un 5'-fosfato accanto a un 3'-OH",
  "La ligasi salda solo le estremità piatte, non quelle coesive",
  ], 3,
  "La DNA ligasi forma un legame fosfodiestere tra il 3'-OH di un nucleotide e il 5'-fosfato del nucleotide adiacente: se mancano tutti i 5'-fosfati non può saldare nulla. Defosforilare solo il vettore serve proprio a impedirne la richiusura su se stesso (non è nelle sbobine).",
  note="Sbobina di Biochimica I, p. 260: c'è scritto che la DNA ligasi salda «tramite un legame fosfodiestere tra un 5'OH e un 3'P di due nucleotidi adiacenti»; la versione corretta è tra il 3'-OH di un nucleotide e il 5'-fosfato dell'altro (Lehninger).")

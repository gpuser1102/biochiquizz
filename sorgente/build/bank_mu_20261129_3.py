"""Giro 2026-11-29, blocco 3 – ultimi fatti non coperti della lezione 8 di Biologia molecolare
(sintesi de novo e salvataggio delle purine, poliammine)."""
from bank_common import q

BM = "Biologia molecolare"

q("u1129-201", "bm8-denovo", "a", "lezione 8", "Oltre a trasferire l'ammino della glutammina, che cosa cambia l'amidotransferasi sul ribosio del PRPP?", [
  "Inverte la configurazione del C1' da α a β, quella presente nei nucleotidi",
  "Toglie il fosfato in 5', che verrà riaggiunto solo dopo la sintesi dell'IMP",
  "Riduce il C2' e trasforma subito il ribosio in desossiribosio per la sintesi del DNA",
  "Sposta il pirofosfato dal C1' al C5' del ribosio, attivandolo",
  "Isomerizza il ribosio 5-fosfato a ribulosio 5-fosfato",
  ], 0,
  "La glutammina PRPP amidotransferasi sostituisce il pirofosfato sul C1' con un gruppo amminico (5-fosforibosilamina) e nel farlo converte lo zucchero dall'anomero α a β, la configurazione del legame N-glicosidico dei nucleotidi.",
  src=BM)

q("u1129-202", "bm8-denovo", "m", "lezione 8", "Quale tappa della sintesi de novo delle purine, a differenza della chiusura dell'anello a 5 termini, non richiede ATP?", [
  "La chiusura dell'anello a 6 termini da parte della IMP cicloidrolasi",
  "L'aggiunta dell'intera molecola di glicina alla 5-fosforibosilamina da parte della GAR sintetasi",
  "Il trasferimento dell'ammino della glutammina al FGAR",
  "L'aggiunta dell'intero aspartato al CAIR",
  "La carbossilazione dell'aminoimidazolo ribonucleotide (AIR) da parte della carbossilasi",
  ], 0,
  "Usano ATP l'aggiunta della glicina (GAR sintetasi), l'ammino della glutammina (FGAM sintetasi), la chiusura dell'anello imidazolico (AIR sintetasi), la carbossilazione dell'AIR e l'aggiunta dell'aspartato. L'ultima chiusura, che forma l'IMP, non lo richiede.",
  note="Sbobina di Biologia molecolare, lezione 8 (riassunto): dice che l'anello a 5 termini si chiude «mediante una reazione di idrolisi»; è una condensazione (con perdita di acqua) che consuma ATP, catalizzata dall'AIR sintetasi.",
  src=BM)

q("u1129-203", "bm9-salvataggio", "m", "lezione 8", "Come si formano spermidina e spermina a partire dalla putrescina?", [
  "Ricevono gruppi propilamminici dalla S-adenosilmetionina decarbossilata",
  "Ricevono gruppi metilici dalla S-adenosilmetionina non decarbossilata",
  "Ricevono gruppi amminici dalla glutammina, con consumo di ATP",
  "Si condensano con altra ornitina grazie a una decarbossilasi PLP-dipendente",
  "Ricevono unità monocarboniose dal N¹⁰-formil-tetraidrofolato",
  ], 0,
  "La putrescina deriva dalla decarbossilazione dell'ornitina. La SAM decarbossilata cede un gruppo propilamminico alla putrescina (spermidina) e un altro alla spermidina (spermina); resta la 5'-metiltioadenosina, da cui la fosforilasi libera adenina, recuperata dall'APRT.",
  note="Sbobina di Biologia molecolare, lezione 8: chiama il sottoprodotto «5 metil adenosina» e il prodotto della fosforilasi «metilribosio 1-P»; sono la 5'-metiltioadenosina e il metiltioribosio 1-fosfato (il nome dell'enzima, metiltioadenosina fosforilasi, è corretto).",
  src=BM)

q("u1129-204", "bm9-salvataggio", "l", "lezione 8", "Perché la mutazione D193N inattiva completamente l'HGPRT?", [
  "L'aspartato 193 lega il Mg²⁺ che stabilizza il legame del nucleotide",
  "L'aspartato 193 è il nucleofilo che attacca il C1' del PRPP",
  "La sostituzione rompe il ponte disolfuro che tiene unite le due subunità",
  "L'asparagina introdotta viene glicosilata e blocca il sito attivo",
  "L'aspartato 193 lega l'IMP nel sito allosterico inibitorio",
  ], 0,
  "Tra le mutazioni dell'HGPRT citate a lezione, G69E inattiva del tutto l'enzima (Lesch-Nyhan), D134G lo inattiva in parte (artrite gottosa), D193N impedisce il legame del Mg²⁺ che stabilizza il nucleotide e lo inattiva completamente.",
  src=BM)

q("u1129-205", "bm8-regolazione", "h", "lezione 8", "Un farmaco inibisce soprattutto l'isoforma II della IMP deidrogenasi. Su quali cellule agisce di più, e perché?", [
  "Sulle cellule in attiva proliferazione, come i linfociti attivati, che esprimono l'isoforma II per fare GMP",
  "Sugli eritrociti, che non hanno l'amidotransferasi e producono GMP solo con l'isoforma II",
  "Sugli epatociti quiescenti, che usano l'isoforma II costitutiva per mantenere costante il rapporto ATP/GTP",
  "Sui neuroni, perché l'isoforma II è l'unica che converte direttamente l'AMP in GMP",
  "Su tutte le cellule allo stesso modo, perché l'isoforma II è quella costitutiva",
  ], 0,
  "L'IMP deidrogenasi (IMP → XMP, con NAD⁺) apre il ramo del GMP. L'isoforma I è costitutiva; l'isoforma II è legata alla crescita ed è espressa nelle cellule in proliferazione, che quindi risentono di più del blocco. Non è nelle sbobine, ma su questo principio si basa l'acido micofenolico, immunosoppressore usato nei trapianti.",
  src=BM)

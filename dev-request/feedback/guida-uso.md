# Usare Cat-Tracker

Cat-Tracker tiene la lista delle cose da fare, giorno per giorno, in semplici file di testo. Tu dici all'agente cosa vuoi, con parole tue, e lui aggiorna la lista.

## Le tre cose da sapere

- **Stream**: un filone di lavoro, per esempio `amici-animali`. È una cartella dentro quella in cui stai lavorando.
- **Giornata**: un file dello stream con i task di quel giorno, per esempio `amici-animali/2026-12-19.md`.
- **Gattino o stellina**: 😺 vuol dire giornata aperta, ⭐️ giornata chiusa.

Serve Python 3.

## Una giornata dall'inizio alla fine

### 1. Crea lo stream

> crea un tracker amici-animali con lavare l'ippopotamo e portare a spasso il pescerosso

L'agente crea la giornata di oggi:

```markdown
amici-animali - 2026-12-19 - 😺

- [ ] lavare l'ippopotamo
- [ ] portare a spasso il pescerosso
```

Indica subito almeno un task: uno stream vuoto non si può creare. Se vuoi partire da un altro giorno, di' quale.

### 2. Aggiungi quello che ti viene in mente

> aggiungi far volare la paperotta patty nel forno

Il task va in fondo alla lista. Se lo vuoi in un altro punto, dillo: "mettilo per primo".

### 3. Spunta quello che hai fatto

> ho lavato l'ippopotamo, spuntalo

Basta descrivere il task, non serve il testo esatto. Puoi anche dire più cose insieme, come "ho passeggiato il pescerosso e metti in postpone il task di Patty".

### 4. Rimanda quello che non è per adesso

> metti in postpone il task di Patty, è stata brava

Il task esce dalla giornata e finisce tra le attività future dello stream, con il motivo che hai dato. L'agente non lo riprende se non glielo chiedi.

Rimandare non è cancellare. Per eliminare un'attività del tutto, togli a mano la sua riga da `future-activities.md` e il suo file dalla cartella `future-activities/`.

### 5. Chiudi la giornata

> chiudiamo la giornata

La giornata prende la stellina. I task non finiti passano al giorno lavorativo successivo, quelli fatti restano dove sono. Se hai finito tutto, non viene creata nessuna nuova giornata.

Se hai più stream aperti, di' quale: "chiudi la giornata di amici-animali".

### 6. Il giorno dopo, riparti da qui

> ci sono giornate col gattino?

L'agente elenca gli stream con una giornata aperta nella cartella in cui stai lavorando.

## Lavori in più passi

Un task può contenere dei passi:

> aggiungi "testare il plugin audio su Fedora5.2", con questi passi: tirare fuori il vecchio P90 dalla soffitta, controllare la spina, lanciare il player

Puoi aggiungerne altri in seguito:

> aggiungi un passo per compilare il player e uno per masterizzare il CD

I passi nuovi vanno in coda, quindi qui il lancio resta prima della compilazione. Per sistemare l'ordine:

> sposta il lancio del player in coda, non ho ancora compilato e masterizzato il CD

Se chiudi la giornata a metà del lavoro, il task si divide. Nella giornata chiusa restano i passi fatti, e `[-]` indica che il task continua in un altro giorno:

```markdown
- [-] testare il plugin audio su Fedora 5.2
  - [x] tirare fuori il vecchio P90 dalla soffitta
  - [x] controllare la spina
  - [x] compilare il player
```

Nella giornata nuova trovi quelli che mancano:

```markdown
- [ ] testare il plugin audio su Fedora 5.2
  - [ ] masterizzare il CD
  - [ ] lanciare il player
```

Task e passi si spuntano separatamente. Quando hai finito l'ultimo passo, chiedi di spuntare anche il task principale.

## Scegliere i giorni lavorativi

Senza configurazione, i giorni lavorativi vanno da lunedì a venerdì: chiudendo il venerdì, il lavoro passa al lunedì. Le festività non sono considerate.

> /cat-tracker:setup-cat-tracker con sabato e domenica inclusi

L'agente ti chiede dove salvare la scelta:

- **Questo progetto**: vale solo nella cartella in cui stai lavorando.
- **Livello utente**: vale in tutti i progetti che non hanno una configurazione propria.

Se ci sono entrambe, vince quella del progetto. Per sapere quale è in uso, chiedi "quali sono i miei giorni lavorativi e da quale file arrivano?".

## Cosa dire, in breve

Di solito basta una frase. Se preferisci essere esplicito, in Claude Code puoi scrivere il comando.

| Vuoi | Di' per esempio | Comando |
|---|---|---|
| Iniziare un filone di lavoro | "crea un tracker amici-animali con…" | `/cat-tracker:start-tracker` |
| Aggiungere task o passi | "aggiungi…" | `/cat-tracker:add-task` |
| Spuntare un task | "ho compilato il player, spuntalo" | nessuno, basta chiederlo |
| Cambiare l'ordine | "sposta il lancio in coda" | nessuno, basta chiederlo |
| Rimandare | "metti in postpone…" | `/cat-tracker:postpone-task` |
| Chiudere la giornata | "chiudiamo la giornata" | `/cat-tracker:close-day` |
| Vedere cosa è aperto | "ci sono giornate col gattino?" | `/cat-tracker:find-open-days` |
| Scegliere i giorni lavorativi | "includi sabato e domenica" | `/cat-tracker:setup-cat-tracker` |

Puoi anche aprire il file della giornata e spuntare, aggiungere o riordinare a mano. Lascia com'è la parte "Agent instructions" in fondo: serve all'agente.

## Se qualcosa non torna

**Il lavoro è finito di domenica.** La domenica è tra i tuoi giorni lavorativi. Cambiali, oppure indica il giorno quando chiudi: "chiudi la giornata e sposta tutto a lunedì".

**L'agente dice che il giorno scelto non è lavorativo.** Non si può spostare lavoro su un giorno fuori dalla configurazione. Scegline un altro o aggiungi quel giorno.

**Uno stream ha più giornate aperte.** Succede se non chiudi quelle vecchie. L'agente propone di unirle: se accetti, i task non finiti vanno in una sola giornata e le altre vengono chiuse.

**Uno stream non compare tra quelli aperti.** La ricerca parte dalla cartella in cui stai lavorando. Controlla di essere in quella giusta, o indica all'agente dove cercare.

**Hai aggiornato il plugin ma l'agente si comporta come prima.** Apri una sessione nuova: quella in corso può usare ancora le istruzioni vecchie.

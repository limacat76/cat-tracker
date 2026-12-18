[text](../esempi/JIRA-910623/2026-12-18.md)
[text](../esempi/write-chapter/2026-12-18.md)
[text](formato-workday.md)

Il footer va bene nell'intenzione ma il testo proposto è troppo lungo: specifichiamo bene che la forma attuale dell'esempio del testo non è quella definitiva ma proviamo con un file di formato nella skill e rimando, con giusto tre o quattro righe di reminder. In effetti nella proposta così va contro il "Vincolo di non inquinamento" [vedi README.md](README.md). Se hai bisogno di vedere il minimo indispensabile usa la skill investigate di pstack e chiedi a agenti claude haiku di vedere cosa farebbero se trovassero una riga minimale. Fai diverse prove anche con `claude -p` Rimetti a posto anche formato-workday.

[text](README.md)
[text](skill-and-scripts.md)

Prerequisito aggiuntivo: le skill devono essere scritte con progressive disclosure. Metti come requisito la progressive disclosure e crea un nuovo file (o aggiorna skill-and-scripts) partendo da ciò che è scritto in "Appendice 1: progressive disclosure". (Un caso generico non basato sul nostro caso)

# Appendice 1: progressive disclosure

Cerco la documentazione ufficiale di Anthropic sulle Agent Skills e sulla progressive disclosure.

Ho trovato tre fonti: la panoramica sulle Agent Skills di Anthropic, la guida "Skill authoring best practices" e la specifica aperta su agentskills.io. Ecco il succo, con uno scheletro da copiare.

## Come funziona: tre livelli di caricamento

Le skill vivono su filesystem, e questo permette a Claude di caricare le informazioni a tappe, solo quando servono, invece di occupare il contesto fin dall'inizio. In pratica:

| Livello | Cosa viene caricato | Quando | Costo |
|---|---|---|---|
| 1. Catalogo | `name` + `description` | All'avvio della sessione | ~100 token per skill |
| 2. Istruzioni | Il corpo di `SKILL.md` | Quando la skill si attiva | < 5000 token consigliati |
| 3. Risorse | `scripts/`, `references/`, `assets/` | Solo se servono | Variabile |

Questa è la tabella dei tier della specifica. Il punto chiave è che i file allegati non occupano contesto finché nessuno li apre, quindi puoi metterci documentazione API completa, dataset grandi o tanti esempi senza pagare nulla se restano inutilizzati.

## Regole pratiche per scriverla

**1. `SKILL.md` fa da indice, non da manuale.** Anthropic la paragona all'indice di una guida di onboarding, che rimanda Claude ai file di dettaglio. Il corpo deve restare sotto le 500 righe: quando ti avvicini al limite, sposta il contenuto in file separati.

**2. Tre pattern di suddivisione:**
- *Guida generale con riferimenti*: sezioni brevi del tipo "Compilazione moduli → vedi FORMS.md". Claude apre FORMS.md, REFERENCE.md o EXAMPLES.md solo quando gli servono.
- *Organizzazione per dominio*: una cartella `reference/` con un file per area (finanza, vendite, prodotto…). Così una domanda sulle vendite carica solo i file sulle vendite.
- *Dettagli condizionali*: il caso semplice sta inline, quelli avanzati vanno in file a parte. Claude legge REDLINING.md o OOXML.md solo se l'utente ha bisogno di quelle funzioni.

**3. Un solo livello di profondità.** Questa è la regola che quasi tutti violano. Claude a volte legge i file annidati solo in parte (per esempio con `head -100`), quindi ogni riferimento va linkato direttamente da `SKILL.md`. La catena SKILL.md → advanced.md → details.md è sbagliata; va bene che SKILL.md punti direttamente ad advanced.md, reference.md ed examples.md.

**4. Un indice in cima ai file lunghi.** Sopra le 100 righe metti un sommario all'inizio del file, così Claude vede tutto il contenuto anche quando ne legge solo l'anteprima.

**5. Dichiara se uno script va eseguito o letto.** Scrivi chiaramente "Esegui `analyze_form.py`" (in quel caso consuma token solo l'output) oppure "Vedi `analyze_form.py` per l'algoritmo". Per gli script di utilità conviene quasi sempre eseguirli, perché è più affidabile ed efficiente.

**6. La `description` è l'unica cosa sempre in contesto, quindi trattala bene.** Scrivila in terza persona e fai capire sia cosa fa la skill sia quando usarla. Una descrizione tipo "Aiuta con i documenti" equivale a non scriverla. Per il nome valgono questi vincoli: massimo 64 caratteri, solo minuscole, numeri e trattini, niente tag XML, niente "anthropic" o "claude", e si consiglia il gerundio (es. `processing-pdfs`).

**7. Nomi di file parlanti e percorsi relativi.** Usa sempre lo slash in avanti e dai ai file nomi che descrivono il contenuto, tipo `form_validation_rules.md` e non `doc2.md`. I percorsi partono dalla radice della skill, per esempio `references/REFERENCE.md` o `scripts/extract.py`.

## Scheletro di esempio

```
revising-manuscripts/
├── SKILL.md              # panoramica + mappa (<500 righe)
├── references/
│   ├── deep-pov.md       # con sommario in cima se >100 righe
│   ├── dialoghi.md
│   └── worldbuilding.md
├── scripts/
│   └── check_filter_words.py
└── assets/
    └── scheda-capitolo.md
```

```markdown
---
name: revising-manuscripts
description: Revises fantasy and sci-fi manuscript chapters for POV consistency, dialogue and pacing. Use when the user asks to review, edit or critique a chapter or scene.
---

# Revisione manoscritti

## Flusso base
1. Leggi il capitolo e individua il POV.
2. Esegui `scripts/check_filter_words.py <file>` e usa l'output.
3. Scrivi le note usando `assets/scheda-capitolo.md`.

## Approfondimenti (leggi solo se servono)
- **Problemi di POV o distanza narrativa** → [references/deep-pov.md](references/deep-pov.md)
- **Dialoghi rigidi o tag ridondanti** → [references/dialoghi.md](references/dialoghi.md)
- **Incoerenze di ambientazione** → [references/worldbuilding.md](references/worldbuilding.md)
```

Il trucco sta tutto nella sezione "Approfondimenti": ogni voce dice *quando* aprire il file, non soltanto *che* esiste. Se il trigger non è scritto, Claude apre tutto per sicurezza oppure non apre niente.

Se vuoi, posso scriverti una skill vera partendo da un tuo flusso di lavoro, già divisa in questo modo.
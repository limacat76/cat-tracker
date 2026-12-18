# Progressive disclosure

Guida generica per scrivere una skill. L'esempio non è il tracker.

## Requisiti

**Requisito.** Le skill sono scritte con progressive disclosure.

## Tre livelli di caricamento

Le skill stanno sul filesystem. L'agente carica le informazioni a tappe, solo quando servono.

| Livello | Cosa viene caricato | Quando | Costo |
| --- | --- | --- | --- |
| 1. Catalogo | `name` + `description` | All'avvio della sessione | circa 100 token per skill |
| 2. Istruzioni | Il corpo di `SKILL.md` | Quando la skill si attiva | meno di 5000 token consigliati |
| 3. Risorse | `scripts/`, `references/`, `assets/` | Solo se servono | variabile |

I file allegati non occupano contesto finché nessuno li apre.

## Regole

`SKILL.md` fa da indice. Il corpo resta sotto le 500 righe. Quando ci si avvicina al limite, il dettaglio va in file separati.

Tre modi di spezzare:

- Guida generale con riferimenti. Una sezione breve rimanda a `FORMS.md`, `REFERENCE.md` o `EXAMPLES.md`.
- Organizzazione per dominio. Una cartella `reference/` con un file per area. Una domanda sulle vendite carica solo i file sulle vendite.
- Dettagli condizionali. Il caso semplice sta inline. I casi avanzati stanno in file a parte.

Un solo livello di profondità. Ogni riferimento è linkato direttamente da `SKILL.md`. La catena `SKILL.md` → `advanced.md` → `details.md` è sbagliata.

Sopra le 100 righe, un file lungo ha un indice in cima.

Dichiarare se uno script va eseguito o letto. "Esegui `analyze_form.py`" oppure "Vedi `analyze_form.py` per l'algoritmo". Per gli script di utilità conviene eseguirli.

La `description` è l'unica cosa sempre in contesto. Si scrive in terza persona. Dice cosa fa la skill e quando usarla. Il nome ha al massimo 64 caratteri, solo minuscole, numeri e trattini, niente tag XML, niente `anthropic` o `claude`. Si consiglia il gerundio, per esempio `processing-pdfs`.

Nomi di file parlanti. Percorsi relativi con `/`, dalla radice della skill, per esempio `references/REFERENCE.md` o `scripts/extract.py`.

Nella sezione approfondimenti, ogni voce dice quando aprire il file.

## Scheletro di esempio

```text
revising-manuscripts/
├── SKILL.md
├── references/
│   ├── deep-pov.md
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

Se il trigger non è scritto, l'agente apre tutto per sicurezza oppure non apre niente.

# Layout di directory e file

## Requisiti

**Requisito.** Il sistema si basa su directory e file.

**Requisito.** Le directory possono non essere versionate.

**Requisito.** Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

**Requisito.** Uno o più file sono i file di workday.

**Requisito.** Ogni stream ha uno `<slug-contesto>`. Il contesto si passa come parametro.

## Directory dello stream

**Feedback accettato.** Il nome della directory di lavoro è `<slug-contesto>/`. Non si usa più `<radice-tracker>/`.

**Feedback accettato.** Le giornate stanno direttamente in `<slug-contesto>/`. Non c'è `giornate/`. Non c'è `file/`. L'agente vede subito giornate e file dello stream.

**Feedback accettato.** Non si risolve la radice con `CAT_TRACKER`. Non si cerca `setup.md` risalendo le directory. Quelle strade contrastano con tante directory piccole ed effimere.

**Feedback accettato.** Un tracker per stream. L'utente può avere più stream, oppure uno solo enorme. Lo stream unico enorme è sconsigliato.

## Come si indica il contesto

**Feedback accettato.** Comandi e agenti ricevono `<slug-contesto>` come parametro. Esempio, il path della directory dello stream, oppure lo slug se il comando ha già una radice di ricerca.

**Proposta.** Il parametro si chiama `--context`. Accetta il path della directory `<slug-contesto>/`.

**Proposta.** Hai chiesto se il file di giornata può portare istruzioni minime, così un riferimento a `2026-12-18.md` basta all'agente. Nel feedback è una possibilità, non una regola chiusa.

**Proposta.** Sotto la riga di stato, il file di giornata ha un commento HTML di una riga:

```markdown
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->
```

L'agente che apre il file ricava skill e contesto da quella riga e dalla riga di stato. Il commento non è un task e non contiene risultati.

## Albero proposto

```text
JIRA-910623/
  2026-12-18.md
  2026-12-21.md
  formula_che_ci_hanno_insegnato_gli_alieni.md
  risultato.md
  difficolta_ad_applicare_la_formula_aliena.md
  future-activities.md
  future-activities/
    rivedere-il-setup.md
```

| Path | Ruolo |
| --- | --- |
| `<slug-contesto>/AAAA-MM-GG.md` | Un file di workday per data. |
| file nella stessa directory | Input e output nominati dalle checkbox. |
| `future-activities.md` | Indice del lavoro fuori dallo stream corrente. |
| `future-activities/` | Un file di contesto per ogni attività rinviata. |

**Feedback accettato.** Il setup dei giorni non sta in questa directory. Vedi [setup dei giorni](setup-giorni.md).

**Proposta.** I path nelle checkbox sono relativi a `<slug-contesto>/`. Un path assoluto è ammesso se il file sta altrove.

**Proposta.** Il nome del file di giornata è la data `AAAA-MM-GG.md`. `close-day` usa quel nome per trovare il giorno da chiudere e il giorno di destinazione.

## Cosa non entra nella giornata

Log di sessione, risultati di un task, e stato di altri stream non stanno nel file di workday. I risultati stanno nei file di output. Le giornate chiuse restano su disco. L'agente che lavora oggi non le legge, salvo che un task le nomini.

## Più stream

**Feedback accettato.** Ogni `<slug-contesto>/` è indipendente. `close-day` agisce su un solo contesto. [find-open-days](find-open-days.md) può guardare più directory sotto una radice.

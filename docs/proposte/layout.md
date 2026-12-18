# Layout di directory e file

## Requisiti

**Requisito.** Il sistema si basa su directory e file.

**Requisito.** Le directory possono non essere versionate.

**Requisito.** Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

**Requisito.** Uno o più file sono i file di workday.

## Due forme confrontate

Forma A. Una directory tracker con `setup.md`, una directory `giornate`, e una directory per i file di input e output.

Forma B. I file di giornata sparsi dove capita, più un file indice che elenca i path.

Questa proposta sceglie la forma A. Un agente trova setup, giornate e file con path fissi. La forma B serve se le giornate devono stare in più alberi, ed è una [domanda aperta](../domande-aperte.md).

## Radice del tracker

**Proposta.** La radice è una directory qualsiasi. Il path sta fuori dal repo di codice se lo vuoi. Il tracker non richiede git.

Come un agente trova la radice, senza un path cablato nel codice:

1. Se esiste la variabile d'ambiente `CAT_TRACKER`, quella è la radice.
2. Altrimenti, se la directory corrente o un suo antenato contiene `setup.md` e `giornate/`, quella è la radice.
3. Altrimenti l'agente o il comando si ferma e chiede il path.

Il repo di codice può restare ignaro del tracker. Nessun file del tracker deve stare nel repo di codice.

## Albero proposto

```text
<radice-tracker>/
  setup.md
  giornate/
    2026-12-18.md
    2026-12-21.md
  file/
    formula_che_ci_hanno_insegnato_gli_alieni.md
    risultato.md
    difficolta_ad_applicare_la_formula_aliena.md
```

| Path | Ruolo |
| --- | --- |
| `setup.md` | Giorni lavorativi. Se manca, vale lunedì-venerdì. |
| `giornate/AAAA-MM-GG.md` | Un file di workday per data. |
| `file/` | Posto di default per input e output nominati nelle checkbox. |

**Proposta.** I file di workday sono esattamente i file `giornate/AAAA-MM-GG.md`. Il nome del file è la data della giornata. close-day usa quel nome per trovare il giorno da chiudere e il giorno di destinazione.

**Proposta.** I path nelle checkbox sono relativi alla radice del tracker. Un path assoluto è ammesso se il file sta altrove.

La directory `file/` è una convenzione. Una checkbox può puntare a un path relativo qualsiasi sotto la radice, o a un path assoluto.

## Cosa non entra nel tracker

Log di sessione, risultati di un task, e stato di altre giornate non stanno nel file di workday. I risultati stanno nei file di output. Le giornate chiuse restano su disco come archivio, e l'agente che lavora oggi non le legge.

## Più tracker

**Proposta.** Ogni radice è un tracker indipendente. Un utente può avere un tracker per progetto di codice, o un tracker unico. close-day agisce su una sola radice.

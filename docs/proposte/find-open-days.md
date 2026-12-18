# Ricerca dei giorni aperti

## Requisiti

**Requisito.** Esiste un comando che cerca, sotto una directory radice, le sottodirectory che hanno il gattino.

Serve a vedere quali stream hanno ancora una giornata aperta.

## Comando

**Proposta.** Il comando si chiama `find-open-days`.

```text
find-open-days --root /path/to/streams
```

`--root` è la directory che contiene più `<slug-contesto>/`.

Lo script guarda ogni sottodirectory immediata. In ciascuna legge i file `AAAA-MM-GG.md`. Se la riga di stato contiene il gattino, quello stream ha un giorno aperto.

## Output

**Proposta.** Una riga per giornata aperta, stesso ordine della riga di stato:

```text
JIRA-910623 - 2026-12-18 - 😺
ALTRO-STREAM - 2026-12-17 - 😺
```

Se non c'è nessun gattino, l'output è vuoto e il comando esce con successo.

## Cosa non fa

Non apre `future-activities`. Non chiude giornate. Non entra nelle directory che non hanno file `AAAA-MM-GG.md`.

Se uno stream può avere più giorni col gattino insieme, il comando li elenca tutti. Se invece ogni stream deve avere al massimo un giorno aperto, è una [domanda aperta](../domande-aperte.md).

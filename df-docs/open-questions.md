# Domande aperte

## 1. Quali directory ricevono il `.gitignore`?

Cat-Tracker crea tre tipi di directory:

- lo stream, con `start-tracker`
- `future-activities/` dentro lo stream, con `postpone-task`
- `.claude/`, `.grok/` o `.cursor/`, se manca, con `setup-cat-tracker --project`

**Proposta.** Solo lo stream.

**Perché.** Il `.gitignore` dello stream copre già `future-activities/`. Se l'utente lo cancella per versionare lo stream, anche le attività future devono essere versionate. In `.claude/`, `.grok/` e `.cursor/` un `*` nasconderebbe a git anche le impostazioni e le skill di progetto aggiunte dopo.

Esatto.

## 2. Che cosa fa `ct:mode` quando l'utente lo lancia?

`df-mode` tiene l'agente dentro un ciclo per tutta la chat. Per `ct:mode` va deciso quanto l'agente agisce di sua iniziativa.

Ok, chiamiamolo ct:ct-mode

**Proposta.** All'avvio l'agente esegue `find-open-days.py`, mostra gli stream aperti e chiede su quale lavorare se sono più di uno. Per il resto della chat traduce le richieste nei [comandi](skill.md#dalla-richiesta-al-comando) e spunta un task quando lo ha finito e verificato. Aggiunge, rinvia, unisce e chiude solo quando l'utente lo chiede.

Esatto
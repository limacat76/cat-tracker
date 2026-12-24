# Design: plugin `ct`

> Rimuovi `df-docs/` prima della pull request.

Cat-Tracker diventa il plugin `ct`, con una skill `ct:ct-mode` che raccoglie le regole comuni alle altre. Ogni stream nuovo contiene un `.gitignore` che lo tiene fuori da git, e gli script Python hanno l'estensione `.py` e passano da ruff.

## Documenti

1. [gitignore.md](gitignore.md): il `.gitignore` negli stream nuovi.
2. [script-python.md](script-python.md): estensione `.py`, ruff, versione di Python.
3. [plugin-ct.md](plugin-ct.md): il prefisso `ct:`, i manifest, l'installazione.
4. [skill.md](skill.md): `ct:ct-mode`, le skill senza duplicazioni, le prove con i modelli.
5. [open-questions.md](open-questions.md): le domande aperte.

## Per chi implementa

Quando questi documenti non specificano qualcosa, non fermarti a chiedere all'utente. Dimostra che la tua scelta funziona, oppure implementa la soluzione più semplice. Alla fine riporta ogni scelta.

# Proposte di design

Queste pagine descrivono una forma proposta del sistema. Nessuna di queste scelte è ancora un requisito, salvo dove la pagina marca una riga come **Requisito**.

Ordine di lettura:

1. [Layout di directory e file](layout.md)
2. [Formato del workday](formato-workday.md)
3. [Input e output delle attività](input-output.md)
4. [Setup dei giorni lavorativi](setup-giorni.md)
5. [Comando close-day](close-day.md)
6. [Comportamento delle attività ad albero](albero.md)

I punti da rivedere insieme stanno in [domande aperte](../domande-aperte.md).

## Forma scelta

Il tracker è una directory. Dentro stanno il setup, le giornate e i file di input e output. Un agente che esegue un task legge la riga di quel task e i file di input che la riga nomina. Scrive gli esiti nei file di output. Sul workday cambia al massimo la checkbox.

Due forme scartate in questa proposta:

- Una riga libera come l'esempio, senza campi `in` e `out`. Un agente deve indovinare quali backtick sono input e quali sono output.
- File di metadati accanto a ogni task. Il workday resta corto, ma un agente deve aprire più file per un solo task.

## Vincolo di non inquinamento

**Requisito.** Un agente che legge il workday non deve inquinarsi con dati inutili, e non deve inquinare il workday.

**Proposta.** Il workday contiene solo le checkbox dei task. Risultati, note, errori e stato di altri tracker stanno in altri file. close-day è l'unico scrittore che riorganizza le checkbox tra giornate. L'agente che esegue un task può solo barrare quella checkbox.
# [text](../requisiti.md)

```> Il sistema è leggero. Serve a tracciare il lavoro in task. Si usa dentro ambienti testuali come Grok Build o Claude Code.```

Non sarebbe meglio definire meglio harness testuali e come viene invocato (skill + script) per indirizzare il lavoro?

```## Punti aggiunti dopo il feedback```

Per favore come regola non mantenere la storia come `punti aggiunti dopo il feedback` integra direttamente i file e le proposte: il rischio è sempre che agenti futuri vedono più versioni della stessa riga e si confondono. Oppure passa [nome modello censurato] e cancella metà dei file riassumendo male il resto. 

La storia è git, non il testo. Non pensare che FEEDBACK.md sia permanente.

# [text](find-open-days.md)

Rivediamolo anche come skill che wrappa il comando. Visto che --path è l'unica opzione può anche essere invocato senza path.

/find-open-days /path/to/streams

Cmq elenca tutti gli stream che hanno ALMENO un gattino.

Anzi in generale cominciamo a ragionare su due livelli: le skill chiamate dall’utente e gli script per automatizzare il lavoro.

# [text](future-activities.md)

Mi raccomando rendi molto imperativo che se una attività è sotto future-activities.md non ci si ritorna.

Attenzione che "lo stesso stream" è impreciso. Certo, il testo fisicamente viene scritto sotto future-activities in quello stream, ma il destinatario è un task che verrà fatto nel futuro fuori da quello stream, come la dicitura "non in questa storia: ripulire l'argenteria" che metti a fondo di un jira. Quindi: se l'agente dice "l'elefante ha mangiato troppo" e l'utente dice /postpone-task mettere a dieta l'elefante, l'agente scrive le sue impressioni che l'elefante ha mangiato troppo in future-activities/elefante-a-dieta.md . Il lavoro verrà fatto in un nuovo stream che è out of scope rispetto all'attuale, e l'utente potrà usare quella directory con i file per lavorarci sopra. Il grosso problema sono gli agenti che senza istruzioni precise vogliono mettere l'elefante a dieta e continuano a voler mettere a dieta l'elefante e ti salutano con "hey quando mettiamo l'elefante a dieta? CE LO CHIEDE L'EUROPA", che francamente è una rottura di scatole.

# [text](input-output.md)

meglio se usiamo in: out: come marker per lo script

`**Proposta.** Se `in` o `out` manca, la riga resta valida. Un task può non avere file.`

Esatto.

`Il parser accetta solo i campi. La forma libera non entra nella validazione.`

Pensiamo qualcosa tipo

`python3 add-task.py file-col-gattino.md --text "La discesa dei cavoli in salita" --in "discesa.md" --out "cavoli.md" "strada.md"` 

Aggiungerà "- [ ] La discesa dei cavoli in saliti in: `discesa.md` out: `cavoli.md` `strada.md`"

Non prendere `add-task.py` o il python3 come definitivi, è illustrativo.
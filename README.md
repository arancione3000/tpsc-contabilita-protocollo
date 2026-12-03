# TPSC / Contabilità — Protocollo personale

Istruzioni da applicare agli esercizi di **libro giornale, partita doppia e liquidazione IVA**.

## File principali

- **[`AGENTS.md`](AGENTS.md)** — prompt/protocollo completo e vincolante da leggere prima di svolgere gli esercizi.
- **[`piano-dei-conti.md`](piano-dei-conti.md)** — trascrizione del piano dei conti autorizzato delle pagine 588-589.
- **`riferimenti/`** — fotografie originali del piano dei conti.

## Workflow per l'assistente AI

Quando lo studente invia un esercizio:

1. leggere tutto l'esercizio;
2. recuperare e leggere integralmente `AGENTS.md` da questo repository;
3. consultare `piano-dei-conti.md` e, se necessario, le fotografie originali;
4. svolgere l'esercizio;
5. eseguire la checklist finale prima di consegnare.

Il repository è la **fonte canonica**: se le istruzioni vengono aggiornate qui, usare la versione più recente.

## Controllo rapido del libro giornale

Con Python 3, senza installare librerie:

```sh
python3 controlla-giornale.py esempi/assestamento.csv
```

L'esempio è inventato: l'ammortamento delle attrezzature è già dato, non calcolato.
Per controllare un esercizio, copia il CSV e usa una riga per ogni conto della scrittura:

- `scrittura`: numero progressivo; ripetilo per i conti della stessa scrittura;
- `conto`: codice esatto dal piano dei conti, per esempio `02.12`;
- `dare`/`avere`: compila una sola colonna, con un importo positivo in formato italiano (es. `1.250,50`).

Se usi Excel, imposta la colonna dei codici come testo e salva il CSV UTF-8 con separatore `;`.
Lo script indica la riga o la scrittura da correggere, anche quando il totale generale quadra.
Controlla aritmetica e codici, **non** quale conto usare, il suo verso, le date, il calcolo dell'IVA
né le richieste della traccia. Per questi aspetti resta obbligatoria la checklist di [AGENTS.md](AGENTS.md).

Test: `python3 -B -m unittest discover -s tests -v`.

# TPSC / Contabilità — Protocollo personale

Istruzioni da applicare agli esercizi di **libro giornale, partita doppia e liquidazione IVA**.

## File principali

- **[`AGENTS.md`](AGENTS.md)** — prompt/protocollo completo e vincolante da leggere prima di svolgere gli esercizi.
- **[`piano-dei-conti.md`](piano-dei-conti.md)** — trascrizione del piano dei conti autorizzato delle pagine 588-589.
- **`riferimenti/`** — foto di riferimento del piano dei conti.

## Usa il protocollo in una chat

Apri [il prompt da copiare](AGENTS.md#0-prompt-da-copiare-per-ogni-esercizio) nella versione del repository che vuoi usare. Incolla il blocco insieme alla traccia e, se la chat non può aprire i link come immagini, allega solo la foto della pagina o il ritaglio pertinente.

[Pagine 588 e 589 del piano dei conti](AGENTS.md#5-piano-dei-conti-autorizzato): le foto sono nel repository e sono disponibili anche come file diretti. La copia di pag. 589 è incompleta; per le righe mancanti serve una foto più nitida.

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

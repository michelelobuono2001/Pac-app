# PAC portafoglio: prima versione

App personale (PWA) per il piano di accumulo. Funziona da tablet, si installa dalla schermata Home.

## File
- `index.html`: l'app (calcolo del PAC, posizioni, storico, backup).
- `etfs.json`: elenco degli strumenti, ISIN, ticker Yahoo, target. È l'unico posto da modificare per cambiare strumenti o pesi.
- `fetch_prices.py`: scarica i prezzi di chiusura da Yahoo Finance e scrive `prices.json`.
- `prices.json`: ultimi prezzi. Lo aggiorna lo script.
- `.github/workflows/aggiorna-prezzi.yml`: esegue lo script ogni giorno lavorativo dopo la chiusura.
- `sw.js`, `manifest.webmanifest`, `icon.svg`: installazione come app e uso offline.

## Dati personali
Quote, valori e versato restano nel browser del tablet (localStorage). Non finiscono nel repository. Usa il pulsante "Copia backup" per salvarli altrove.

## Come provarla
1. Dalla cartella del progetto: `python -m http.server 8000`, poi apri `http://localhost:8000`.
2. Per il tablet serve un indirizzo raggiungibile, per esempio GitHub Pages. Su un repository privato Pages richiede un piano a pagamento; con un repository pubblico sono pubblici i prezzi (non le tue posizioni).
3. Su Android, Chrome: menu → "Aggiungi a schermata Home".

## Limiti noti
- Yahoo Finance non è un'API ufficiale: può interrompersi. In quel caso l'app chiede di inserire i prezzi a mano.
- I prezzi sono di chiusura del giorno precedente, non in tempo reale.
- Ticker non ancora verificati: Value Europa (D5BL, ticker Yahoo mancante), obbligazioni inflation-linked (ISIN mancante), XDWH (ISIN mancante), Small cap value su Borsa Italiana.
- Le vendite (XDEM, XHYA, PCOM) non sono gestite: l'app non propone mai vendite, le registri a mano nel broker.
- Le minusvalenze da ETF e la regola di ribilanciamento non sono ancora nel codice.
- Il valore dei private markets (EQT, Apollo) va inserito a mano dal NAV.
- Non ho ancora testato lo script né l'aggiornamento automatico con i tuoi dati reali.

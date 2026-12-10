
"Di quale di queste due persone ti fideresti di più?" Mostrare `test_<coppia>_domanda.png`, poi `test_<coppia>_risposta.png`. In tutte le coppie il **Volto A** è del cluster negativo (0) e il **Volto B** del cluster positivo (1). 

| # | coppia (file) | A (cluster 0) | B (cluster 1) | affidabilità A / B | felicità A / B | età* A / B | attrattività A / B |
|---|---|---|---|---|---|---|---|
| 1 | `donne` (consigliata) | 515 | 103 | 37 / 69 | 26 / 62 | 26 / 27 | 67 / 66 |
| 2 | `uomini` | 122 | 810 | 38 / 65 | 24 / 68 | 28 / 29 | 51 / 54 |
| 3 | `uomini_maturi` | 730 | 839 | 38 / 61 | 38 / 76 | 51 / 52 | 37 / 44 |
| 4 | `donne_mature` | 513 | 143 | 46 / 75 | 22 / 76 | 45 / 44 | 51 / 53 |
| 5 | `asiatiche` | 838 | 119 | 57 / 77 | 44 / 69 | 31 / 30 | 67 / 64 |
| 6 | `ispaniche` | 750 | 27 | 48 / 69 | 23 / 77 | 31 / 36 | 53 / 56 |
| 7 | `mediorientali` | 548 | 345 | 49 / 64 | 29 / 80 | 43 / 38 | 45 / 50 |

*Tutti i valori sono **percepiti** (medie 0-100 dei giudizi). I punteggi completi sono in `punteggi.csv`.

**Perché questi volti.** Ogni volto è vicino al centroide del proprio cluster K-Means (coppia 1 nel 25% più vicino, le altre nel 35%), quindi è tipico del suo gruppo. Dentro ogni coppia genere, etnia ed età percepiti sono quasi uguali (età entro 6 anni) e l'attrattività differisce di meno di 8 punti. Tra le coppie che rispettano questi vincoli è stata scelta quella con la differenza di affidabilità più grande. La differenza quindi non si spiega con queste caratteristiche: cambia soprattutto l'espressione.

L'affidabilità non era tra le variabili usate per il clustering, eppure il cluster "positivo" è giudicato molto più affidabile. Quasi tutto passa dall'espressione (felicità), come prevede il modello valenza/dominanza di Oosterhof e Todorov.


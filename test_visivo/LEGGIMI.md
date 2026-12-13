# Test visivo: "Di chi ti fideresti di più?"

Lo usiamo per aprire la presentazione. Mostriamo due volti, chiediamo al pubblico di quale persona si fiderebbe di più e poi riveliamo a quale gruppo (cluster) appartiene ciascun volto.

## Come si usa
Le coppie 1 e 2 sono quelle che usiamo all'orale; le altre sono di riserva. `tutte_le_coppie.png` le mostra tutte insieme.

1. Mostra `coppiaN_domanda.png`: due volti, A e B, senza altre informazioni.
2. Chiedi: "Di quale di queste due persone ti fideresti di più?" e fai votare per alzata di mano.
3. Mostra `coppiaN_risposta.png`: sotto ogni volto ci sono il cluster e i punteggi di affidabilità, felicità, estroversione e dominanza.

In ogni coppia il **volto A** viene dal cluster 0 (volti percepiti meno felici e più dominanti) e il **volto B** dal cluster 1 (volti percepiti più felici, estroversi e vigili).

## Le coppie
| coppia | come vengono percepiti | volto A (cluster 0) | volto B (cluster 1) | affidabilità A / B | felicità A / B |
|---|---|---|---|---|---|
| 1 | donne, circa 26 anni | 515 | 103 | 37 / 69 | 26 / 62 |
| 2 | donne, circa 45 anni | 513 | 143 | 46 / 75 | 22 / 76 |
| 3 | uomini, circa 28 anni | 122 | 810 | 38 / 65 | 24 / 68 |
| 4 | uomini, circa 51 anni | 730 | 839 | 38 / 61 | 38 / 76 |
| 5 | donne asiatiche, circa 30 anni | 838 | 119 | 57 / 77 | 44 / 69 |
| 6 | donne ispaniche, circa 33 anni | 750 | 27 | 48 / 69 | 23 / 77 |
| 7 | uomini mediorientali, circa 40 anni | 548 | 345 | 49 / 64 | 29 / 80 |

Tutti i valori sono **percepiti**: sono le medie, da 0 a 100, dei giudizi dati dai partecipanti (anche genere, età ed etnia). I punteggi completi sono in `punteggi.csv`.

## Perché proprio questi volti
- Ogni volto è **tipico del suo gruppo**: è vicino al centro (centroide) del proprio cluster K-Means.
- Nella stessa coppia i due volti sembrano **simili** per genere, età (al massimo 6 anni di differenza) ed etnia, e sono giudicati **quasi ugualmente attraenti** (meno di 8 punti di differenza).
- Quindi la differenza di affidabilità non si spiega con queste caratteristiche: a cambiare è soprattutto l'**espressione**.

## Cosa mostra
L'affidabilità **non** è tra le variabili usate per il clustering, eppure i volti del cluster 1 sono giudicati molto più affidabili. La differenza passa quasi tutta dalla felicità percepita, come prevede il modello valenza-dominanza di Oosterhof e Todorov (2008).

## Rigenerare le immagini
```
python genera_test_visivo.py attribute_means.csv <cartella images della repo OMI> <cartella di output>
```
Le immagini dei volti vengono dalla cartella `images` della [repository OMI](https://github.com/jcpeterson/omi) (licenza CC BY-NC-SA 4.0).

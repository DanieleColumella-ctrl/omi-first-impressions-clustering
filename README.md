# Le prime impressioni: come percepiamo i volti?

Progetto per l'esame di **Principi e modelli della percezione**.
Sofia Cretto (48521A), Daniele Columella (62987A)

## Domanda
I volti si raggruppano in profili di impressioni sociali simili?

## Dataset
**One Million Impressions (OMI)**: Peterson, Uddenberg, Griffiths, Todorov, Suchow (2022), *Deep models of superficial face judgments*, PNAS 119(17). Repository originale: https://github.com/jcpeterson/omi (licenza CC BY-NC-SA 4.0).

- 1.004 volti **sintetici** (generati con StyleGAN2), ~1,3 milioni di giudizi su 34 attributi (scala 0-100).
- Usiamo `attribute_means.csv`: una riga per volto, una colonna per la valutazione media di ogni attributo. Copia in `data/`.

## Metodo
1. Descrizione del dataset (campioni, variabili, tipi, valori mancanti).
2. Scelta di 5 impressioni sociali: `happy`, `alert`, `outgoing`, `familiar`, `dominant`.
3. Distribuzioni e correlazioni.
4. Standardizzazione (z-score), motivata dalle varianze diverse.
5. K-Means con K da 2 a 8.
6. Profilo dei cluster, visualizzazione con PCA.
7. Stabilità e sensibilità con l'Adjusted Rand Index.
8. Variabili importanti: test di Mann-Whitney e Random Forest.
9. Confronto con attributi non usati nel clustering (affidabilità, attrattività, genere ed età percepiti).

## Risultati principali
- K = 2 (silhouette 0,363): un gruppo di volti percepiti più felici, estroversi e vigili (587) e uno meno felice e più dominante (417).
- Soluzione stabile tra inizializzazioni diverse; regge togliendo `happy` o `outgoing` (ARI ≈ 0,83-0,86), ma cambia del tutto usando tutti i 34 attributi (ARI ≈ 0).
- Il cluster "positivo" è percepito molto più affidabile (66 vs 50), pur senza usare `trustworthy` nel clustering: coerente con il modello valenza-dominanza di Oosterhof e Todorov (2008).

## Come eseguire
```bash
pip install -r requirements.txt
jupyter notebook OMI_kmeans.ipynb
```
## File
- `OMI_kmeans.ipynb`: tutto il codice.
- `data/attribute_means.csv`: dati (dalla repository OMI, non modificati).
- `figures/`: grafici usati nella presentazione.
- `test_visivo/`: test di apertura della presentazione ("di chi ti fideresti di più?") con coppie di volti dei due cluster; istruzioni in `test_visivo/LEGGIMI.md`, script in `test_visivo/genera_test_visivo.py`.





Per rispettare la clausola *ShareAlike*, tutto il contenuto di questa repository è distribuito con la stessa licenza CC BY-NC-SA 4.0 (solo uso non commerciale, citando la fonte).


# Le prime impressioni: come percepiamo i volti?

Progetto per l'esame di **Principi e Modelli della Percezione**.  
**Sofia Cretto e Daniele Columella**

## Obiettivo

Analizzare le impressioni sociali suscitate dai volti e verificare se sia possibile raggruppare i volti sulla base di valutazioni percepite simili, utilizzando l'algoritmo non supervisionato **K-Means**.

## Dataset

Il progetto utilizza **One Million Impressions (OMI)**, in particolare `attribute_means.csv` del [repository originale](https://github.com/jcpeterson/omi). Il file contiene **1.004 volti sintetici** e **34 attributi** con le valutazioni medie degli osservatori, oltre alla colonna identificativa `stimulus`.

Sono stati selezionati cinque attributi: `happy`, `alert`, `outgoing`, `familiar`, `dominant`.

**Le valutazioni sono impressioni soggettive**, non caratteristiche reali delle persone ritratte. K-Means viene applicato alle valutazioni numeriche, non ai pixel delle immagini.

## Analisi svolte

1. Esplorazione del dataset: dimensioni, dati mancanti, statistiche descrittive.
2. Distribuzioni delle cinque variabili e matrice delle correlazioni.
3. Standardizzazione con `StandardScaler` e confronto con dati non standardizzati.
4. Scelta del numero di cluster tramite **Silhouette Score** per K da 2 a 8.
5. Applicazione di **K-Means** con K = 2 e confronto dei profili medi dei cluster.
6. Visualizzazione in due dimensioni mediante **PCA**.
7. Verifiche di stabilità e sensibilità mediante **Adjusted Rand Index (ARI)**.
8. Confronto descrittivo delle medie di attributi non usati nel clustering, tra cui `trustworthy`.
9. Individuazione dei volti più vicini ai centroidi dei cluster.

## Risultati principali

- **K = 2** presenta il Silhouette Score maggiore tra quelli provati: **0,363**. La separazione è moderata.
- **Cluster 0:** 417 volti, con punteggi medi inferiori di `happy` e `outgoing` e superiori di `dominant`.
- **Cluster 1:** 587 volti, con punteggi medi superiori di `happy`, `outgoing` e `alert`.
- Le prime due componenti PCA spiegano circa **l'80,83% della varianza** dei dati standardizzati: non è una misura di accuratezza.
- I test ARI descrivono quanto i raggruppamenti coincidono variando inizializzazioni o attributi: la stabilità non dimostra l'esistenza di categorie naturali.

## File principali

- `OMI_kmeans.ipynb` — notebook Python con codice, grafici e risultati.
- `PP_OMI.pdf` — presentazione del progetto.
- `data/` — dati utilizzati per l'analisi, se presenti nella repository.
- `figures/` — grafici e immagini prodotti dal progetto.

## Come eseguire

Il progetto è stato sviluppato in **Google Colab** con Python. Aprire `OMI_kmeans.ipynb` da GitHub in Colab ed eseguire tutte le celle nell'ordine. È necessaria una connessione Internet per scaricare i dati dal repository originale se il file locale non è disponibile e per recuperare le immagini rappresentative.

## Strumenti

Python, Google Colab, Pandas, NumPy, Matplotlib, Seaborn e Scikit-learn.

## Uso dell'intelligenza artificiale

L'AI è stata utilizzata come supporto per comprendere e modificare parti del codice, chiarire il significato delle metriche e revisionare le spiegazioni. I suggerimenti sono stati confrontati con le variabili presenti nel notebook e con i risultati ottenuti; le interpretazioni non sono state accettate automaticamente.

## Limiti

I volti sono sintetici; le valutazioni sono soggettive e possono riflettere stereotipi. Le variabili `happy` e `outgoing` sono fortemente correlate. Le partizioni dipendono dalla selezione degli attributi e **non** definiscono tipi reali di persone.

**Fonte:** Peterson et al. (2022), *Deep models of superficial face judgments*, PNAS. [Dataset OMI su GitHub](https://github.com/jcpeterson/omi).

# archivio-ippica

Script che archivia una giornata di corse da grandeippicaitaliana.it: per ogni gara
italiana fa uno screenshot della pagina intera, legge il link del player Brightcove e
scarica il video con yt-dlp. Lo usa una persona non sviluppatrice, su Windows.

Lingua del progetto: italiano (codice, commenti, messaggi a schermo, documentazione).

## Stato
Prototipo. Provato solo contro un sito finto locale con `--solo-link`.

Non ancora verificato:
- esecuzione sul sito vero;
- download reale con yt-dlp;
- se il sito espone i dati in JSON (lo script elenca in `_riepilogo.txt` le risposte
  con content-type JSON che vede).

## File
- `ippica.py` - tutto il programma; impostazioni in cima al file
- `avvia.bat` - avvio con doppio click (fine riga CRLF)
- `README.md` - istruzioni per l'utente finale (fine riga CRLF)

## Comandi
```
pip install playwright yt-dlp
python -m playwright install chromium
python ippica.py                      # scelta del giorno sul calendario, poi INVIO
python ippica.py 01-01-2016           # giorno diretto (GG-MM-AAAA)
python ippica.py 01-01-2016 --solo-link
```
FFmpeg deve essere nel PATH (non richiesto con `--solo-link`).

Variabili d'ambiente per le prove: `IPPICA_ARCHIVIO` (cartella archivio),
`IPPICA_SITO` (indirizzo base), `IPPICA_NASCOSTO=1` (browser senza finestra).

La repo non contiene test automatici. Per provare senza il sito vero, servire in locale
pagine con la stessa struttura descritta sotto e puntarci `IPPICA_SITO`.

## Struttura del sito
Base: `https://database.grandeippicaitaliana.it` (il sito principale la mostra in un iframe).

| Cosa | Percorso |
|---|---|
| Giorno | `/risultati/AAAA-MM-GG` |
| Ippodromo in un giorno | `/risultati/giornata/{G\|T}/{codice}/{data}` |
| Gara | `/risultati/corsa/{G\|T}/{codice}/{data}/{id}` |
| Gara estera | `/risultati/esteri/corsa/...` (esclusa) |

`G` = galoppo, `T` = trotto. L'`id` nell'indirizzo non è il numero della corsa.

- Icona video: elemento con title o nome accessibile "Video della corsa n. ...".
- Il link Brightcove compare dopo il click, in `iframe[src*="players.brightcove.net"]`.
- Le pagine sono disegnate via JavaScript: aspettare il contenuto prima di leggerle.

## Regole dell'archivio
- Percorso: `D:\Desktop\Archivio Ippica\AAAA\M-Mese\GG-MM-AAAA` (es. `2016\1-Gennaio\01-01-2016`).
- Screenshot: `Ippodromo - Corsa NN.png`; se esiste già non viene rifatto.
- Video: nome predefinito di yt-dlp. Non cambiarlo: serve a riconoscere i file già scaricati.
- `_link.txt` e `_riepilogo.txt` sono generati dallo script e riscritti a ogni esecuzione.
- Un `.txt` senza `_` iniziale è un appunto dell'utente: lo script chiede conferma.
- `SOTTOCARTELLE = True` mette i file in una cartella per ippodromo (predefinito: `False`).

## Vincoli
- Un giorno per esecuzione, scelto dall'utente: nessun avanzamento automatico nel calendario.
- Mantenere la pausa tra le pagine (`PAUSA`).
- Il `robots.txt` del database esclude `/prestazioni`: non visitarlo.
- Il sito dichiara tutti i diritti riservati: video per archivio personale, da non ridistribuire.
- Non aggiungere alla repo video, screenshot o documenti con dati personali.

## Da confermare con l'utente finale
- File nella cartella del giorno o in sottocartelle per ippodromo.
- Significato delle gare evidenziate in giallo e se vanno trattate diversamente.
- Se includere le corse estere.

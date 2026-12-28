# Archiviatore corse

Salva sul computer una giornata di corse italiane di grandeippicaitaliana.it:
per ogni gara fa la foto della pagina intera (screenshot) e scarica il video.

È un prototipo, non ancora provato sul sito vero: la prima volta controlla bene
il risultato (vedi "La prima prova").

## Installazione (una volta sola)

1. Installa Python da https://www.python.org/downloads/ spuntando
   "Add python.exe to PATH".
2. Apri il Prompt dei comandi (tasto Windows, scrivi `cmd`, premi INVIO) e
   scrivi queste due righe, una alla volta:

       pip install playwright yt-dlp
       python -m playwright install chromium

3. Installa FFmpeg e aggiungilo al PATH. Per controllare, apri un nuovo Prompt
   e scrivi `ffmpeg`: non deve rispondere "comando non riconosciuto".
4. Metti `ippica.py` e `avvia.bat` nella stessa cartella, dove preferisci.
5. Controlla che esista la cartella dell'archivio: `D:\Desktop\Archivio Ippica`.
   Se non c'è, creala.

## Come si usa

1. Doppio click su `avvia.bat`. Si aprono una finestra nera e il browser, sul
   giorno 01-01-2016.
2. Nel browser scegli sul calendario il giorno che vuoi e aspetta che compaiano
   i risultati.
3. Torna alla finestra nera e premi INVIO.
   Se premi INVIO senza cambiare giorno, viene archiviato il 01-01-2016.
4. Aspetta. Il browser passa da solo tra le gare: non toccarlo e non chiudere
   la finestra nera. Nella finestra nera compare una riga per ogni gara.
5. Poi il browser si chiude e partono i download dei video, che possono
   richiedere parecchio tempo.
6. Alla fine compare un avviso con il numero di corse, video ed errori.
   Premi OK, poi un tasto per chiudere la finestra nera.

Si archivia **un giorno alla volta**. Per un altro giorno, avvia di nuovo.

## Cosa trovi

I file sono in una cartella per giorno, per esempio:

    D:\Desktop\Archivio Ippica\2016\1-Gennaio\01-01-2016

| File | Cos'è |
|---|---|
| `Pisa - Corsa 01.png` | la foto della pagina di una gara |
| file video | il video di una gara, con il nome dato dal sito del video |
| `_link.txt` | gli indirizzi dei video |
| `_riepilogo.txt` | quante gare, quali sono senza video, quali errori |

Non rinominare i video: il nome serve a riconoscere quelli già scaricati.

`_link.txt` e `_riepilogo.txt` vengono riscritti a ogni avvio: non scriverci
appunti. Per i tuoi appunti usa un altro file `.txt`, con un nome che non inizi
con `_`. Se lo script lo trova nella cartella del giorno chiede
`Procedo lo stesso? (s/n)`: scrivi `s` e premi INVIO per continuare.

## La prima prova

Fai un solo giorno, poi apri la cartella e controlla che:

- ci sia una foto per ogni gara italiana, completa fino in fondo;
- i video si vedano e corrispondano alle gare;
- in `_riepilogo.txt` non ci siano errori.

Le corse estere (per esempio Vincennes) non vengono salvate.

## Se qualcosa va storto

Puoi sempre rilanciare lo stesso giorno: le foto e i video già presenti non
vengono rifatti, si recupera solo quello che manca.

| Cosa leggi o vedi | Cosa fare |
|---|---|
| `Non trovo l'archivio` | Crea la cartella indicata nel messaggio |
| `FFmpeg non e' nel PATH` | Installa FFmpeg (punto 3 dell'installazione) |
| `Nessuna corsa italiana trovata` | Controlla di aver scelto il giorno giusto |
| `ERRORE` accanto a una gara | Rilancia lo stesso giorno |
| I video non si scaricano più | Scrivi `pip install -U yt-dlp` nel Prompt, poi riprova |
| La finestra nera mostra un lungo testo che inizia con `Traceback` | Aspetta che il giorno sia caricato prima di premere INVIO. Se si ripete, copia il testo e mandalo a chi segue il programma |

## Usi facoltativi

Apri la cartella del programma, clicca sulla barra dell'indirizzo, scrivi `cmd`
e premi INVIO. Poi:

    python ippica.py 01-01-2016               va diretto a quel giorno
    python ippica.py 01-01-2016 --solo-link   come sopra, ma senza scaricare i video

## Impostazioni

Si cambiano aprendo `ippica.py` con il Blocco note, nelle prime righe sotto
`IMPOSTAZIONI`.

| Voce | A cosa serve |
|---|---|
| `ARCHIVIO` | la cartella dell'archivio |
| `SOTTOCARTELLE` | `True` per avere una sottocartella per ogni ippodromo |
| `PAUSA` | secondi di attesa tra una gara e l'altra: non ridurla, serve a non sovraccaricare il sito |

## Da ricordare

Il sito dichiara tutti i diritti riservati: i video sono per il tuo archivio
personale e non vanno ridistribuiti.

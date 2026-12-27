ARCHIVIATORE CORSE - prototipo

INSTALLAZIONE (una volta sola)
1. Installa Python da https://www.python.org/downloads/ spuntando "Add python.exe to PATH".
2. Apri il Prompt dei comandi e scrivi:
      pip install playwright yt-dlp
      python -m playwright install chromium
3. FFmpeg deve essere nel PATH (scrivendo "ffmpeg" nel Prompt non deve dare
   "comando non riconosciuto").

USO
1. Metti ippica.py e avvia.bat nella stessa cartella, dove preferisci.
2. Doppio click su avvia.bat: si apre il browser.
3. Scegli il giorno sul calendario, aspetta i risultati, poi premi INVIO nella finestra nera.
4. Alla fine compare un avviso.

COSA TROVI NELLA CARTELLA DEL GIORNO
- uno screenshot per gara (es. "Pisa - Corsa 01.png")
- i video .mp4
- _link.txt       i link Brightcove
- _riepilogo.txt  gare senza video, errori, risposte JSON viste

DA SAPERE
- Cartella archivio: D:\Desktop\Archivio Ippica (si cambia in cima a ippica.py).
- Tutto va nella cartella del giorno. Per avere una sottocartella per ippodromo,
  metti SOTTOCARTELLE = True.
- Se rilanci lo stesso giorno, non rifa' gli screenshot gia' presenti.
- Le corse estere (es. Vincennes) sono escluse.
- Se i download smettono di funzionare: pip install -U yt-dlp

PRIMA PROVA
Fai un solo giorno e controlla che screenshot e video siano giusti.
Per provare senza scaricare i video:  python ippica.py 01-01-2016 --solo-link

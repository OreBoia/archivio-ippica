PROVE SU LINUX (ramo Lin)

INSTALLAZIONE (una volta sola, dalla cartella del progetto)
    uv venv .venv
    uv pip install -p .venv/bin/python playwright yt-dlp
    .venv/bin/python -m playwright install chromium
FFmpeg deve essere nel PATH.

USO
    ./avvia.sh                          scelta del giorno sul calendario, poi INVIO
    ./avvia.sh 01-01-2016               giorno diretto
    ./avvia.sh 01-01-2016 --solo-link   senza scaricare i video

L'archivio predefinito e' ~/Documents/test-download-ippica (la cartella deve esistere).
Per usarne un'altra: IPPICA_ARCHIVIO=/percorso ./avvia.sh

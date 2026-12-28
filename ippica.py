"""Archivia una giornata di corse: screenshot di ogni gara e download dei video.

Uso:
    python ippica.py                  apre il browser, scegli il giorno sul calendario
    python ippica.py 01-01-2016       va direttamente a quel giorno
    aggiungi --solo-link per non scaricare i video
"""
import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

# ---------------- IMPOSTAZIONI ----------------
ARCHIVIO = Path(os.environ.get("IPPICA_ARCHIVIO", Path.home() / "Documents" / "test-download-ippica"))
SITO = os.environ.get("IPPICA_SITO", "https://database.grandeippicaitaliana.it")
SOTTOCARTELLE = False   # True = una cartella per ippodromo dentro quella del giorno
PAUSA = 1.5             # secondi tra una pagina e l'altra, per non stressare il sito
TEMA_SCURO = True       # pagine scure, sia a schermo sia negli screenshot
# ----------------------------------------------

MESI = ["Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno", "Luglio",
        "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"]
ICONA_VIDEO = '[title^="Video della corsa"], [aria-label^="Video della corsa"]'
PLAYER = 'iframe[src*="players.brightcove.net"]'
# Solo corse italiane: quelle estere hanno /risultati/esteri/ nell'indirizzo
RE_CORSA = re.compile(r"/risultati/corsa/([GT])/(\w+)/(\d{4}-\d{2}-\d{2})/(\d+)$")
RE_GIORNATA = re.compile(r"/risultati/giornata/([GT])/(\w+)/\d{4}-\d{2}-\d{2}$")


def cartella_giorno(data):
    return (ARCHIVIO / str(data.year) / f"{data.month}-{MESI[data.month - 1]}"
            / data.strftime("%d-%m-%Y"))


def scegli_giorno(page, argomento):
    """Restituisce la data da archiviare, con la pagina del giorno aperta."""
    if argomento:
        data = dt.datetime.strptime(argomento, "%d-%m-%Y").date()
    else:
        page.goto(f"{SITO}/risultati/2016-01-01")
        input("\nScegli il giorno sul calendario, aspetta i risultati, poi premi INVIO qui... ")
        titolo = page.get_by_text(re.compile(r"Risultati del \d{2}-\d{2}-\d{4}")).first
        testo = titolo.inner_text(timeout=10000)
        data = dt.datetime.strptime(re.search(r"\d{2}-\d{2}-\d{4}", testo).group(), "%d-%m-%Y").date()
    page.goto(f"{SITO}/risultati/{data.isoformat()}")
    page.wait_for_selector('a[href*="/risultati/"]', timeout=20000)
    page.wait_for_load_state("networkidle")
    return data


def elenco_corse(page, data):
    """Legge dalla pagina del giorno tutte le corse, con il nome dell'ippodromo."""
    link = page.eval_on_selector_all(
        "a[href]", "els => els.map(e => [e.href, e.innerText])")
    nomi = {}
    for href, testo in link:
        m = RE_GIORNATA.search(href)
        if m and testo.strip():
            nomi[m.groups()] = re.sub(r"\s+(GL|TR)$", "", " ".join(testo.split()))
    corse = []
    for href, testo in link:
        m = RE_CORSA.search(href)
        if not m or m.group(3) != data.isoformat():
            continue
        tipo, codice = m.group(1), m.group(2)
        nome = nomi.get((tipo, codice), codice)
        # stessa citta' con trotto e galoppo nello stesso giorno: li distinguo
        if list(nomi.values()).count(nome) > 1:
            nome += " Galoppo" if tipo == "G" else " Trotto"
        numero = int(testo.split()[0])
        corse.append((nome, numero, href))
    return sorted(set(corse))


def link_video(page):
    """Clicca l'icona del video e legge l'indirizzo del player. None se non c'e' video."""
    icona = page.locator(ICONA_VIDEO)
    if icona.count() == 0:
        return None
    icona.first.click()
    player = page.wait_for_selector(PLAYER, state="attached", timeout=15000)
    return player.get_attribute("src")


def avvisa(testo):
    print("\n" + testo)
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, testo, "Ippica: finito", 0x40040)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data", nargs="?", help="giorno nel formato GG-MM-AAAA")
    parser.add_argument("--solo-link", action="store_true", help="non scarica i video")
    args = parser.parse_args()

    if not ARCHIVIO.is_dir():
        sys.exit(f"Non trovo l'archivio: {ARCHIVIO}")
    if not args.solo_link and not shutil.which("ffmpeg"):
        sys.exit("FFmpeg non e' nel PATH: installalo prima di continuare.")

    video, senza_video, errori, risposte_json = [], [], [], set()
    nuovi = 0

    def annota_json(risposta):
        if "json" in risposta.headers.get("content-type", ""):
            risposte_json.add(risposta.url.split("?")[0])

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=os.environ.get("IPPICA_NASCOSTO") == "1")
        page = browser.new_page(viewport={"width": 1400, "height": 900})
        page.on("response", annota_json)
        if TEMA_SCURO:  # il sito non ha un tema scuro: lo forzo da Chromium
            page.context.new_cdp_session(page).send(
                "Emulation.setAutoDarkModeOverride", {"enabled": True})

        data = scegli_giorno(page, args.data)
        cartella = cartella_giorno(data)

        # I file che iniziano con "_" li crea lo script; gli altri .txt sono appunti tuoi
        appunti = [f.name for f in cartella.glob("*.txt") if not f.name.startswith("_")]
        if appunti:
            risposta = input(f"In {cartella.name} c'e' {appunti[0]}. Procedo lo stesso? (s/n) ")
            if risposta.strip().lower() != "s":
                sys.exit("Fermato.")

        corse = elenco_corse(page, data)
        if not corse:
            sys.exit(f"Nessuna corsa italiana trovata per il {data:%d-%m-%Y}.")
        cartella.mkdir(parents=True, exist_ok=True)
        print(f"\n{data:%d-%m-%Y}: {len(corse)} corse. Cartella: {cartella}\n")

        for nome, numero, url in corse:
            etichetta = f"{nome} - Corsa {numero:02d}"
            destinazione = cartella / nome if SOTTOCARTELLE else cartella
            destinazione.mkdir(exist_ok=True)
            foto = destinazione / f"{etichetta}.png"
            try:
                page.goto(url)
                page.get_by_text(re.compile(rf"Corsa {numero} del ")).first.wait_for(timeout=20000)
                page.wait_for_load_state("networkidle")
                if not foto.exists():
                    page.screenshot(path=str(foto), full_page=True)
                    nuovi += 1
                src = link_video(page)
                if src:
                    video.append((destinazione, src))
                else:
                    senza_video.append(etichetta)
                print(f"  ok  {etichetta}{'' if src else '  (senza video)'}")
            except (PlaywrightError, PlaywrightTimeout) as e:
                errori.append(f"{etichetta}: {str(e).splitlines()[0]}")
                print(f"  ERRORE  {etichetta}")
            time.sleep(PAUSA)
        browser.close()

    (cartella / "_link.txt").write_text(
        "".join(src + "\n" for _, src in video), encoding="utf-8")

    if video and not args.solo_link:
        for destinazione in sorted({d for d, _ in video}):
            urls = [src for d, src in video if d == destinazione]
            # yt-dlp salta da solo i file gia' presenti
            esito = subprocess.run(
                [sys.executable, "-m", "yt_dlp", "-P", str(destinazione), "--", *urls])
            if esito.returncode != 0:
                errori.append(f"yt-dlp: almeno un download fallito in {destinazione.name}")

    riepilogo = [
        f"Giorno: {data:%d-%m-%Y}",
        f"Corse: {len(corse)}",
        f"Screenshot nuovi: {nuovi}",
        f"Link video trovati: {len(video)}",
        "Senza video: " + (", ".join(senza_video) or "nessuna"),
        "Errori: " + ("\n  " + "\n  ".join(errori) if errori else "nessuno"),
        "Risposte JSON viste:",
        *(f"  {u}" for u in sorted(risposte_json) or ["nessuna"]),
    ]
    (cartella / "_riepilogo.txt").write_text("\n".join(riepilogo) + "\n", encoding="utf-8")

    avvisa(f"{data:%d-%m-%Y}: {len(corse)} corse, {len(video)} video, {len(errori)} errori.")


if __name__ == "__main__":
    main()

# Calendario Geniale - GitHub Actions (prima prova)

Questo pacchetto **non** scarica automaticamente post Instagram. Pubblica byte per byte una immagine originale JPG/PNG da un URL diretto che si ha il diritto di usare.

## Istruzioni
1. Crea un repository GitHub e carica il contenuto di questo ZIP, mantenendo `.github/workflows/calendario.yml`.
2. In **Settings > Pages**, seleziona **Deploy from a branch**, branch `main`, cartella `/docs`.
3. In **Actions**, apri `Calendario Geniale - immagine originale`, poi **Run workflow** e incolla un **URL diretto HTTPS di un JPG/PNG**, non l'URL di un post Instagram.
4. Il file sara disponibile a `https://TUO-UTENTE.github.io/NOME-REPO/oggi.jpg` oppure `oggi.png` secondo il formato originale.
5. Per esecuzione programmata, imposta la variabile repository `CALENDAR_IMAGE_URL` in **Settings > Secrets and variables > Actions > Variables**. **Attenzione:** e un URL fisso, NON identifica da solo il post del giorno. Senza una sorgente quotidiana che aggiorni tale URL, non si ottiene il calendario del giorno.

## Limiti importanti
- Non viene cambiato nemmeno un pixel dell'immagine originale.
- L'azione pianificata gira alle 00:17 e 23:17 UTC (per coprire la fascia dell'01:00 italiana con ora legale/solare), ma puo subire ritardi; se l'URL non cambia, ripubblica lo stesso contenuto.
- GitHub Pages serve HTTPS: il Kindle 4 ha verificato solo HTTP. Occorre testare HTTPS o predisporre un intermediario compatibile.
- FBInk puo mostrare JPG/PNG; il file non e automaticamente ridimensionato nel repository.
- Verificare autorizzazioni e diritti di riutilizzo prima di pubblicare immagini di terzi su Pages.

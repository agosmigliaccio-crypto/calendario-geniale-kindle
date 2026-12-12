#!/usr/bin/env python3
"""Scarica soltanto da un URL diretto autorizzato; non estrae contenuti Instagram."""
import datetime as dt
import os
from pathlib import Path
from urllib.request import Request, urlopen

url = (os.getenv('MANUAL_URL') or os.getenv('IMAGE_URL') or '').strip()
if not url:
    print('Nessun URL diretto configurato: immagine precedente conservata.')
    raise SystemExit(0)
if not url.startswith('https://'):
    raise SystemExit('Richiesto URL HTTPS diretto di immagine.')
req = Request(url, headers={'User-Agent': 'KindleCalendar/1.0'})
with urlopen(req, timeout=25) as r:
    content = r.read(12 * 1024 * 1024 + 1)
if len(content) > 12 * 1024 * 1024:
    raise SystemExit('Immagine troppo grande (>12 MB).')
if content.startswith(b'\x89PNG\r\n\x1a\n'):
    suffix = '.png'
elif content.startswith(b'\xff\xd8\xff'):
    suffix = '.jpg'
else:
    raise SystemExit('Il contenuto non e un PNG/JPEG: nessuna modifica.')
out = Path('docs')
out.mkdir(exist_ok=True)
for stale in out.glob('oggi.*'):
    if stale.suffix.lower() in ('.png', '.jpg', '.jpeg') and stale.name != 'oggi' + suffix:
        stale.unlink()
(out / ('oggi' + suffix)).write_bytes(content)
(out / 'aggiornato.txt').write_text(dt.datetime.now(dt.timezone.utc).isoformat() + '\n', encoding='utf-8')
print('Immagine originale pubblicata come docs/oggi' + suffix)

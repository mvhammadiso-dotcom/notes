import json, time
from telefon import *

begin('com.liquid.notes', 'ilova.apk')
start(wait=6)
sh('am', 'force-stop', PKG)
now = int(time.time() * 1000)
H1 = 3600_000
N = [('Bozorlik #uy\n- [x] Non\n- [x] Sut\n- [ ] Pomidor\n- [ ] Guruch\n- [ ] Choy', 'uy', .2, True),
     ('Yangi ilova g‘oyalari #ish\n• Bosh ekranga vidjet\n• Qorong‘i rejim\n• Tezkor qidiruv', 'ish', 2, True),
     ('Sayohat rejasi\nChimyon, shanba kuni soat 8 da\n- [x] Issiq kiyim\n- [ ] Termos', 'notes', 5, False),
     ('O‘qiladigan kitoblar\n1. O‘tkan kunlar\n2. Mehrobdan chayon\n3. Kecha va kunduz', 'notes', 26, False),
     ('Palov retsepti\nGuruch 1 kg, sabzi 1 kg, go‘sht 700 g', 'uy', 50, False),
     ('Yig‘ilish qaydlari\nKeyingi uchrashuv dushanba, soat 10:00', 'ish', 75, False)]
data = dict(version=1, sort='Edited', view='Rows', folders=[dict(id=i, name=n, createdAt=now) for i, n in (('notes', 'Eslatmalar'), ('ish', 'Ish'), ('uy', 'Uy'))],
            notes=[dict(id=f'n{i}', folderId=f, content=c, createdAt=int(now - h * H1), modifiedAt=int(now - h * H1), pinned=p) for i, (c, f, h, p) in enumerate(N)])
json.dump(data, open('/tmp/notes.json', 'w'), ensure_ascii=False)
own = sh('stat', '-c', '%U', f'/data/data/{PKG}').split()[0]
F = f'/data/data/{PKG}/files/notes.json'
adb('push', '/tmp/notes.json', F, check=True)
sh('chown', f'{own}:{own}', F)
sh('restorecon', F)
start(wait=6)
tap('Davom etish', tries=1)
shot('01-jildlar')
tap('Barcha eslatmalar', wait=3, must=True)
shot('02-eslatmalar')
tap('Bozorlik', wait=3, must=True)
shot('03-royxat')
back()
back()
back()
dark(True)
sh('am', 'force-stop', PKG)
start(wait=5)
tap('Barcha eslatmalar', wait=3)
shot('04-qora-rejim')

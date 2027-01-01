"""Konu sayfaları için "son güncelleme" tarihi: deponun gerçek geçmişinden, elle yazılmadan.

Bir konu dosyasının tarihi, <main> içindeki GÖRÜNEN METNİN değiştiği son commit'in tarihidir.
Yalnızca başlık/meta/yapı (ör. toplu marka değişikliği) ya da video bölümündeki kanal adı satırı değiştiyse tarih ilerlemez.
Geçmiş eksikse (sığ klon) hiçbir tarih üretilmez; yanlış tarih yazmaktansa hiç yazmaz.
"""
import html
import re
import subprocess


def _git(kok, *a):
    return subprocess.run(['git', '-C', kok] + list(a), capture_output=True, text=True, encoding='utf-8')


def metin(kaynak):
    m = re.search(r'<main\b[^>]*>(.*?)</main>', kaynak, re.S)
    s = m.group(1) if m else ''
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<p class="kvkanal">.*?</p>', ' ', s, flags=re.S)  # kanal adı satırı konu metni değildir
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def hesapla(kok, klasor='site/konu'):
    """{'hal': '2026-12-30', ...} döner; geçmiş kullanılamıyorsa None."""
    r = _git(kok, 'rev-parse', '--is-shallow-repository')
    if r.returncode != 0 or r.stdout.strip() != 'false':
        return None
    sonuc = {}
    ls = _git(kok, 'ls-files', klasor)
    if ls.returncode != 0:
        return None
    for yol in ls.stdout.split('\n'):
        if not yol.endswith('.html'):
            continue
        g = _git(kok, 'log', '--format=%H %cs', '--', yol)
        satir = [x.split() for x in g.stdout.strip().split('\n') if x.strip()]
        if not satir:
            continue
        onceki = None
        tarih = satir[-1][1]  # en eski commit: dosyanın ilk hali
        # yeniden eskiye git; görünen metin bir öncekinden farklıysa o commit son değişikliktir
        for i, (sha, gun) in enumerate(satir):
            yeni = metin(_git(kok, 'show', '%s:%s' % (sha, yol)).stdout)
            if i + 1 < len(satir):
                eski = metin(_git(kok, 'show', '%s:%s' % (satir[i + 1][0], yol)).stdout)
                if yeni != eski:
                    tarih = gun
                    break
            else:
                tarih = gun
        sonuc[yol.rsplit('/', 1)[1][:-5]] = tarih
    return sonuc

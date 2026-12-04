#!/usr/bin/env python3
# python3 build.py -> index.html（写真セット5案の見比べボード）
import json,html,os
from PIL import Image
W=os.path.expanduser('~/lance-photo-board-work')
SL=[('H1','Hero 1','Meiji Jingu'),('H2','Hero 2','Takeshita Street'),('H3','Hero 3','Shibuya Crossing'),('S1','01','Harajuku Station'),('S2','02','Meiji Jingu'),('S3','03','Takeshita Street'),('S4','04','Shibuya Crossing'),('S5','05','Shibuya PARCO'),('S6','06','Cat Cafe MOCHA'),('S9','09','Akihabara'),('L7','Lunch 07','Maisen'),('L8','Lunch 08','Uobei Shibuya')]
LIVE=dict(H1='meiji-torii-1204',H2='takeshita-candy-1204',H3='crossing-day-1204',S1='station',S2='meiji-torii-1204',S3='takeshita-crepes-1204',S4='crossing-crowd-1204',S5='parco-crowd-1204',S6='mocha03',S9='akiba',L7='maisen-katsu-1204',L8='uobei-tuna-1204')
os.makedirs('img/c1',exist_ok=True)
for s,f in LIVE.items():
    im=Image.open(os.path.expanduser(f'~/lance-family-tour/img/{f}.jpg')).convert('RGB');im.thumbnail((1000,1000));im.save(f'img/c1/{s}.jpg',quality=82)
for n in (2,3,4,5):
    os.makedirs(f'img/c{n}',exist_ok=True)
    for s,_,_ in SL: Image.open(f'{W}/out/set{n}/{s}.jpg').save(f'img/c{n}/{s}.jpg',quality=82)
meta=json.load(open(f'{W}/meta.json'))
CASES=[(1,'現在のライブ表示','いまページに入っている写真そのもの（Wikimedia Commons＋猫カフェ公式サイト）。落ち着いた定番の構成。'),
(2,'人の賑わい重視','どの場所も「人がたくさん歩いている」写真で揃えた案。鳥居の前の参拝客、竹下通りの行列、スクランブル交差点の人波。'),
(3,'色鮮やか重視','青空・カラフルな看板・ポップな店先で揃えた案。ピンクのキャンディ店、竹下通りの派手な門、青空の明治神宮。'),
(4,'家族向けの楽しさ重視','子ども連れ・家族が楽しめる場面で揃えた案。ベビーカーの家族連れ、クレープ屋に並ぶ子ども、任天堂ストア、猫たちのごはん。'),
(5,'食の美味しさ重視','食べ物のアップや食べ歩きで揃えた案。竹下通りのクレープ、トンカツの断面、寿司のネタ。')]
live_cr='Meiji Jingu gate: jessedyck (CC0) / Takeshita Street: Joe Mabel (CC BY-SA 3.0), Fabio Achilli (CC BY 2.0) / Shibuya Crossing: Jakub Hałun (CC BY 4.0), Celuici (CC BY-SA 3.0) / PARCO: Syced (CC0) / Harajuku Station: Tokuzo in Edomura (CC BY-SA 4.0) / Maisen: KoZ (CC BY-SA 4.0) / Uobei: bryan... (CC BY-SA 2.0) / Akihabara: ElHeineken (CC BY 4.0) / Cat cafe: catmocha.jp'
e=html.escape
def cr(n):
    if n==1: return e(live_cr)
    out=[]
    for s,_,nm in SL:
        m=meta[f'{n}-{s}']; out.append(f'<li><b>{s}</b> <a href="{e(m["url"])}">{e(m["title"][:70])}</a> — {e(m["author"])} ({e(m["lic"])})</li>')
    return '<ul>'+''.join(out)+'</ul>'
h=['''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Lance家族ページ 写真セット5案 見比べボード</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#F1EFEA;color:#121212;font:15px/1.6 "Noto Sans JP",-apple-system,sans-serif}
main{max-width:1180px;margin:0 auto;padding:18px 14px 70px}h1{font-size:25px;margin:8px 0 4px;line-height:1.3}
.lead{color:#5D5A54;margin:0 0 14px}.st{background:#121212;color:#fff;padding:9px 13px;font-weight:700;margin:14px 0}
.dir{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr));gap:8px;margin:0 0 6px}
.dir div{background:#fff;border:3px solid #121212;padding:8px 11px;font-size:13.5px}.dir b{display:block;font-size:15px}.dir .n{color:#D9342B}
.mx{overflow-x:auto;-webkit-overflow-scrolling:touch;border:3px solid #121212;background:#fff}
table{border-collapse:collapse;min-width:980px;width:100%}th,td{border:1px solid #d8d4ca;padding:4px;vertical-align:top}
th{background:#121212;color:#fff;font-size:13px;position:sticky;top:0;padding:8px 6px;text-align:left}
th.r{background:#D9342B}td.l{width:112px;font-size:12px;font-weight:800;background:#F1EFEA;position:sticky;left:0;z-index:1}
td.l small{display:block;color:#8c877d;font-weight:700}td img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
.case{margin:26px 0;background:#fff;border:3px solid #121212;padding:12px}.case h2{margin:0 0 2px;font-size:20px}.case h2 i{font-style:normal;background:#D9342B;color:#fff;padding:1px 9px;margin-right:8px}
.case p{margin:0 0 10px;color:#5D5A54}.hero{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:4px;margin-bottom:6px}
.hero img{width:100%;height:100%;object-fit:cover;display:block}.hero img:first-child{grid-row:1/3;aspect-ratio:4/3}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:6px}.g figure{margin:0}.g img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
.g figcaption{font-size:12px;font-weight:700;padding:2px 0}details{margin-top:8px;font-size:12px;color:#5D5A54}summary{cursor:pointer;font-weight:700}li{margin:2px 0}a{color:#D9342B}
</style></head><body><main>
<h1>Lance家族ページ 写真セット5案 見比べボード</h1>
<p class="lead">案1＝いまライブに出ている写真そのもの。案2〜5は別の実写セット（日中・実写のみ）。本番ページはまだ触っていません。選んだ案を伝えてもらえたら、その写真に差し替えます。</p>
<div class="dir">''']
for n,t,d in CASES: h.append(f'<div><b><span class="n">案{n}</span> {e(t)}</b>{e(d)}</div>')
h.append('</div><p class="st">① 並べて比べる（スマホは横にスクロール）</p><div class="mx"><table><tr><th></th>')
for n,t,d in CASES: h.append(f'<th class="{"r" if n==1 else ""}">案{n} {e(t)}</th>')
h.append('</tr>')
for s,lab,nm in SL:
    h.append(f'<tr><td class="l">{e(lab)}<small>{e(nm)}</small></td>'+''.join(f'<td><img loading="lazy" src="img/c{n}/{s}.jpg" alt="案{n} {e(nm)}"></td>' for n,_,_ in CASES)+'</tr>')
h.append('</table></div><p class="st">② 案ごとにページの並びで見る</p>')
for n,t,d in CASES:
    h.append(f'<section class="case" id="c{n}"><h2><i>案{n}</i>{e(t)}</h2><p>{e(d)}</p><div class="hero"><img src="img/c{n}/H1.jpg" alt=""><img src="img/c{n}/H2.jpg" alt=""><img src="img/c{n}/H3.jpg" alt=""></div><div class="g">')
    for s,lab,nm in SL[3:]: h.append(f'<figure><img loading="lazy" src="img/c{n}/{s}.jpg" alt=""><figcaption>{e(lab)} {e(nm)}</figcaption></figure>')
    h.append(f'</div><details><summary>写真クレジット</summary>{cr(n)}</details></section>')
h.append('<p class="lead">注：Maisen は Commons に青山本店の写真が無いため、案1と同じ「まい泉 東京大丸店」撮影の料理写真を使っています（案2と案4、案3と案5は同じ写真を使っています）。Uobei は渋谷道玄坂店で撮られた写真です。猫カフェは店の公式サイトの写真です。</p></main></body></html>')
open('index.html','w').write('\n'.join(h))

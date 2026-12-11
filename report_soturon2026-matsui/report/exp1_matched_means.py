# 実験1：ほかの条件をそろえて比べたときの平均正解率
#   送信機  … 受信機と配置をそろえて、ルータ／AtomS3／ESP32S3 を比べる
#   受信機  … 送信機と配置をそろえて、AtomS3／ESP32S3 を比べる
#   配置    … 送受信機をそろえて、near-near／far-near／far-far を比べる
#   チャネル … 同じ送受信機・far-near で、ch1 と ch11 を比べる
# 同じ条件を複数日に測ったものは、いちばん早い日の測定だけを使う。
# 値は matsui_main.tex の表 tab:exp1_result から手で写したもの。

from collections import defaultdict

# (月, 日, 送信機, 受信機, ch, 配置, 正解率[%])  6/30・7/6・7/21 は同じ日に2配置を測っている
rows = [
    (6, 18, "ルータ",  "AtomS3",  1,  "near-near", 97.8),
    (6, 22, "ルータ",  "AtomS3",  1,  "far-near",  97.5),
    (6, 29, "ルータ",  "AtomS3",  1,  "far-far",   91.0),
    (8, 3,  "ルータ",  "AtomS3",  1,  "near-near", 97.5),
    (8, 4,  "ルータ",  "AtomS3",  1,  "far-near",  100.0),
    (8, 6,  "ルータ",  "AtomS3",  1,  "far-far",   98.0),
    (7, 9,  "ルータ",  "ESP32S3", 1,  "near-near", 96.3),
    (7, 10, "ルータ",  "ESP32S3", 1,  "far-near",  99.3),
    (7, 11, "ルータ",  "ESP32S3", 1,  "far-far",   86.0),
    (6, 30, "AtomS3",  "AtomS3",  11, "near-near", 98.8),
    (6, 30, "AtomS3",  "AtomS3",  11, "far-near",  91.0),
    (7, 3,  "AtomS3",  "AtomS3",  11, "far-far",   99.3),
    (7, 6,  "ESP32S3", "ESP32S3", 11, "near-near", 79.0),
    (7, 6,  "ESP32S3", "ESP32S3", 11, "far-near",  92.5),
    (7, 7,  "ESP32S3", "ESP32S3", 11, "far-far",   80.3),
    (7, 14, "AtomS3",  "ESP32S3", 11, "near-near", 98.3),
    (7, 16, "AtomS3",  "ESP32S3", 11, "far-near",  95.3),
    (7, 20, "AtomS3",  "ESP32S3", 11, "far-far",   99.8),
    (7, 21, "ESP32S3", "AtomS3",  11, "near-near", 99.3),
    (7, 21, "ESP32S3", "AtomS3",  11, "far-near",  96.8),
    (7, 27, "ESP32S3", "AtomS3",  11, "far-far",   96.3),
    (10, 4, "ルータ",  "AtomS3",  1,  "far-near",  91.0),
    (10, 28, "AtomS3", "AtomS3",  11, "far-near",  99.5),
    # チャネルを入れ替えた測定（すべて far-near）
    (9, 7,  "ルータ",  "AtomS3",  11, "far-near",  99.0),
    (9, 8,  "ルータ",  "AtomS3",  11, "far-near",  99.3),
    (9, 10, "ルータ",  "AtomS3",  11, "far-near",  99.8),
    (10, 1, "ルータ",  "AtomS3",  11, "far-near",  96.8),
    (9, 14, "AtomS3",  "AtomS3",  1,  "far-near",  99.8),
    (9, 17, "AtomS3",  "AtomS3",  1,  "far-near",  97.8),
    (9, 24, "ESP32S3", "ESP32S3", 1,  "far-near",  99.5),
    (9, 28, "ESP32S3", "AtomS3",  1,  "far-near",  93.3),
]

TXS = ["ルータ", "AtomS3", "ESP32S3"]
RXS = ["AtomS3", "ESP32S3"]
LAYOUTS = ["near-near", "far-near", "far-far"]

# (送信機, 受信機, ch, 配置) ごとに、いちばん早い日の値だけを残す
first = {}
for m, d, tx, rx, ch, lay, acc in rows:
    key = (tx, rx, ch, lay)
    if key not in first or (m, d) < first[key][0]:
        first[key] = ((m, d), acc)

def acc(tx, rx, ch, lay):
    return first[(tx, rx, ch, lay)][1]

def orig_ch(tx):
    # もとのチャネル：ルータは ch1、マイコンは ch11
    return 1 if tx == "ルータ" else 11

def mean(v):
    return sum(v) / len(v)

def r1(x):
    # 小数第2位を四捨五入（Python の round や書式は 94.65 → 94.6 になることがあるため）
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(str(round(x, 6))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))

def show(title, cols, groups):
    """groups: [(そろえた条件の名前, {比べる値: 正解率})]"""
    print(f"\n=== {title} ===")
    print(f"{'そろえた条件':24s}" + "".join(f"{str(c):>12s}" for c in cols))
    per = defaultdict(list)
    for name, vals in groups:
        print(f"{name:24s}" + "".join(f"{vals[c]:12.1f}" for c in cols))
        for c in cols:
            per[c].append(vals[c])
    print(f"{'平均':24s}" + "".join(f"{r1(mean(per[c])):>12s}" for c in cols)
          + f"   （各 n={len(groups)}）")

# 送信機：受信機と配置をそろえる（もとのチャネルの測定）
show("送信機の違い", TXS,
     [(f"受信{rx} {lay}", {tx: acc(tx, rx, orig_ch(tx), lay) for tx in TXS})
      for rx in RXS for lay in LAYOUTS])

# 受信機：送信機と配置をそろえる
show("受信機の違い", RXS,
     [(f"送信{tx} {lay}", {rx: acc(tx, rx, orig_ch(tx), lay) for rx in RXS})
      for tx in TXS for lay in LAYOUTS])

# 配置：送受信機をそろえる
show("配置の違い", LAYOUTS,
     [(f"{tx}-{rx}", {lay: acc(tx, rx, orig_ch(tx), lay) for lay in LAYOUTS})
      for tx in TXS for rx in RXS])

# チャネル：同じ送受信機・far-near で、ch1 と ch11 の両方を測った組
pairs = [(tx, rx) for tx in TXS for rx in RXS
         if (tx, rx, 1, "far-near") in first and (tx, rx, 11, "far-near") in first]
show("チャネルの違い（far-near）", [1, 11],
     [(f"{tx}-{rx}", {ch: acc(tx, rx, ch, "far-near") for ch in [1, 11]})
      for tx, rx in pairs])

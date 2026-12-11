# 実験1（第5章 表 tab:exp1_result）の正解率を、送信機・受信機・配置ごとに単純平均する。
# 値は matsui_main.tex の表から手で写したもの。表を直したらここも直すこと。

from collections import defaultdict

# (日付, 送信機, 受信機, ch, 配置, 正解率[%])
rows = [
    ("6/18",  "ルータ",  "AtomS3",  1,  "near-near", 97.8),
    ("6/22",  "ルータ",  "AtomS3",  1,  "far-near",  97.5),
    ("6/29",  "ルータ",  "AtomS3",  1,  "far-far",   91.0),
    ("8/3",   "ルータ",  "AtomS3",  1,  "near-near", 97.5),
    ("8/4",   "ルータ",  "AtomS3",  1,  "far-near",  100.0),
    ("8/6",   "ルータ",  "AtomS3",  1,  "far-far",   98.0),
    ("7/9",   "ルータ",  "ESP32S3", 1,  "near-near", 96.3),
    ("7/10",  "ルータ",  "ESP32S3", 1,  "far-near",  99.3),
    ("7/11",  "ルータ",  "ESP32S3", 1,  "far-far",   86.0),
    ("6/30a", "AtomS3",  "AtomS3",  11, "near-near", 98.8),
    ("6/30b", "AtomS3",  "AtomS3",  11, "far-near",  91.0),
    ("7/3",   "AtomS3",  "AtomS3",  11, "far-far",   99.3),
    ("7/6a",  "ESP32S3", "ESP32S3", 11, "near-near", 79.0),
    ("7/6b",  "ESP32S3", "ESP32S3", 11, "far-near",  92.5),
    ("7/7",   "ESP32S3", "ESP32S3", 11, "far-far",   80.3),
    ("7/14",  "AtomS3",  "ESP32S3", 11, "near-near", 98.3),
    ("7/16",  "AtomS3",  "ESP32S3", 11, "far-near",  95.3),
    ("7/20",  "AtomS3",  "ESP32S3", 11, "far-far",   99.8),
    ("7/21a", "ESP32S3", "AtomS3",  11, "near-near", 99.3),
    ("7/21b", "ESP32S3", "AtomS3",  11, "far-near",  96.8),
    ("7/27",  "ESP32S3", "AtomS3",  11, "far-far",   96.3),
    ("10/4",  "ルータ",  "AtomS3",  1,  "far-near",  91.0),
    ("10/28", "AtomS3",  "AtomS3",  11, "far-near",  99.5),
    # チャネルを入れ替えた測定（すべて far-near）
    ("9/7",   "ルータ",  "AtomS3",  11, "far-near",  99.0),
    ("9/8",   "ルータ",  "AtomS3",  11, "far-near",  99.3),
    ("9/10",  "ルータ",  "AtomS3",  11, "far-near",  99.8),
    ("10/1",  "ルータ",  "AtomS3",  11, "far-near",  96.8),
    ("9/14",  "AtomS3",  "AtomS3",  1,  "far-near",  99.8),
    ("9/17",  "AtomS3",  "AtomS3",  1,  "far-near",  97.8),
    ("9/24",  "ESP32S3", "ESP32S3", 1,  "far-near",  99.5),
    ("9/28",  "ESP32S3", "AtomS3",  1,  "far-near",  93.3),
]

# 使う条件：測定をそろえた21条件（表の上7行×3配置）だけ。
# 上の rows の先頭21件がそれにあたる。10/4・10/28・チャネル入れ替えは除く。
USE_ALL_31 = False
use = rows if USE_ALL_31 else rows[:21]

def group_mean(key_index, label, data=None):
    data = use if data is None else data
    groups = defaultdict(list)
    for r in data:
        groups[r[key_index]].append(r[5])
    print(f"--- {label}ごと（{len(data)}条件） ---")
    for k, v in groups.items():
        print(f"{str(k):10s} n={len(v):2d}  平均={sum(v)/len(v):.1f}%")

print(f"全条件 n={len(use)}  平均={sum(r[5] for r in use)/len(use):.1f}%")
group_mean(1, "送信機")
group_mean(2, "受信機")
group_mean(4, "配置")
# チャネルは全31条件で集計する（入れ替え測定を含めるため）
group_mean(3, "チャネル", rows)

# 回転数識別の結果（0618〜0806、日付単位、パケット方向の平均なし）

実行日：2026-12-11

## 実行前の予想（本人）

> 平均することによってノイズの部分が薄れるため、精度は上がるのではないかと予想しています

（この md は「平均なし」の結果。「平均あり」の結果は `results_0618-0806.md`）

## データ

- 元データ・使ったファイル・使わなかったファイルは `results_0618-0806.md` と同じ
- 変換：`convert_txt_to_npy.py 0806 raw`
  - 1ファイル = 1サンプル。CSI の実部・虚部から振幅を計算し、**パケット方向に平均せず**そのまま保存
  - 形状：0618〜0727 は (サンプル数, 300, 64)、0803〜0806 は (サンプル数, 500, 64)（パケット数はそろえていない）
  - 学習ではこれを1サンプルあたり 300×64 = 19,200 個（0803〜0806 は 500×64 = 32,000 個）の特徴量に並べて使う

## 学習・評価の設定（`machine_learning.py <フォルダ名> amplitude`）

- `results_0618-0806.md` と同じ（XGBoost のパラメータ、訓練 64% : 検証 16% : 評価 20%、`stratify` あり、`random_state=0`）
- 評価データ：各日付 400 サンプル（各クラス 100）
- 指標：正解率（accuracy）、F1（macro 平均）

## 結果（日付単位）

送信機・受信機は、フォルダ名の `machine_rpm_<送信機>_<受信機>` から書き写したもの（-n / -f はフォルダ名のまま）。
「最終ラウンド」は学習ログに最後に表示された番号（0始まり）。99 は打ち切りが起きず 100 回すべて学習したことを表す。
※ ch はフォルダ名にも測定環境シートの備考にも表記がないため、「表記がない場合、ルータ送信機は ch1、マイコン送信機は ch11」（本人による）として補った。
※ 0709・0710・0711 はフォルダ名では受信機が atoms3 になっているが、フォルダ名の誤りで、実際の受信機は esp32s3（本人による）。フォルダ列は zip 内の実際のフォルダ名のまま残し、受信機の列・混同行列の見出し・受信機別の並べ替えは esp32s3 として扱った。

| フォルダ | 送信機 | 受信機 | ch※ | パケット数 | 正解率 | F1 | 最終ラウンド |
|---|---|---|---|---|---|---|---|
| 0618_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | ch1 | 300 | 0.7900 | 0.7896 | 32 |
| 0622_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | ch1 | 300 | 0.8400 | 0.8379 | 31 |
| 0629_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | ch1 | 300 | 0.8600 | 0.8607 | 99 |
| 0630_machine_rpm__atoms3-n_atoms3-n | atoms3-n | atoms3-n | ch11 | 300 | 0.7575 | 0.7553 | 99 |
| 0630_machine_rpm_atoms3-f_atoms3-n | atoms3-f | atoms3-n | ch11 | 300 | 0.5175 | 0.5153 | 70 |
| 0703_machine_rpm_atoms3-f_atoms3-f | atoms3-f | atoms3-f | ch11 | 300 | 0.6875 | 0.6925 | 99 |
| 0706_machine_rpm_esp32s3-f_esp32s3-n | esp32s3-f | esp32s3-n | ch11 | 300 | 0.5175 | 0.5162 | 35 |
| 0706_machine_rpm_esp32s3-n_esp32s3-n | esp32s3-n | esp32s3-n | ch11 | 300 | 0.5675 | 0.5663 | 99 |
| 0707_machine_rpm_esp32s3-f_esp32s3-f | esp32s3-f | esp32s3-f | ch11 | 300 | 0.3775 | 0.3796 | 57 |
| 0709_machine_rpm_router-n_atoms3-n | router-n | esp32s3-n | ch1 | 300 | 0.8450 | 0.8376 | 99 |
| 0710_machine_rpm_router-f_atoms3-n | router-f | esp32s3-n | ch1 | 300 | 0.9925 | 0.9925 | 99 |
| 0711_machine_rpm_router-f_atoms3-f | router-f | esp32s3-f | ch1 | 300 | 0.5975 | 0.6037 | 99 |
| 0714_machine_rpm_atoms3-n_esp32s3-n | atoms3-n | esp32s3-n | ch11 | 300 | 0.7975 | 0.7934 | 99 |
| 0716_machine_rpm_atoms3-f_esp32s3-n | atoms3-f | esp32s3-n | ch11 | 300 | 0.6550 | 0.6518 | 99 |
| 0720_machine_rpm_atoms3-f_esp32s3-f | atoms3-f | esp32s3-f | ch11 | 300 | 0.9325 | 0.9322 | 99 |
| 0721_machine_rpm_esp32s3-f_atoms3-n | esp32s3-f | atoms3-n | ch11 | 300 | 0.8625 | 0.8602 | 99 |
| 0721_machine_rpm_esp32s3-n_atoms3-n | esp32s3-n | atoms3-n | ch11 | 300 | 0.6575 | 0.6575 | 99 |
| 0727_machine_rpm_esp32s3-f_atoms3-f | esp32s3-f | atoms3-f | ch11 | 300 | 0.6775 | 0.6768 | 99 |
| 0803_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | ch1 | 500 | 0.8575 | 0.8536 | 99 |
| 0804_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | ch1 | 500 | 0.9750 | 0.9749 | 99 |
| 0806_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | ch1 | 500 | 0.8725 | 0.8727 | 74 |

## 混同行列（件数。行：actual、列：predict。並びは 0 / 3000 / 6000 / 9000 rpm）

| フォルダ | 0rpm 行 | 3000rpm 行 | 6000rpm 行 | 9000rpm 行 |
|---|---|---|---|---|
| 0618_router-n_atoms3-n | 96 4 0 0 | 14 86 0 0 | 0 0 63 37 | 0 0 29 71 |
| 0622_router-f_atoms3-n | 93 0 7 0 | 0 96 3 1 | 0 13 87 0 | 0 11 29 60 |
| 0629_router-f_atoms3-f | 86 9 1 4 | 0 93 3 4 | 0 12 78 10 | 1 4 8 87 |
| 0630_atoms3-n_atoms3-n | 100 0 0 0 | 0 85 9 6 | 0 16 56 28 | 0 7 31 62 |
| 0630_atoms3-f_atoms3-n | 41 29 28 2 | 32 35 33 0 | 32 37 31 0 | 0 0 0 100 |
| 0703_atoms3-f_atoms3-f | 72 8 20 0 | 6 64 30 0 | 26 24 50 0 | 0 5 6 89 |
| 0706_esp32s3-f_esp32s3-n | 100 0 0 0 | 0 32 36 32 | 0 35 30 35 | 0 21 34 45 |
| 0706_esp32s3-n_esp32s3-n | 83 4 5 8 | 4 61 29 6 | 9 23 34 34 | 7 12 32 49 |
| 0707_esp32s3-f_esp32s3-f | 44 34 10 12 | 21 35 28 16 | 10 19 38 33 | 11 19 36 34 |
| 0709_router-n_esp32s3-n※ | 89 6 5 0 | 29 55 16 0 | 3 3 94 0 | 0 0 0 100 |
| 0710_router-f_esp32s3-n※ | 99 1 0 0 | 1 99 0 0 | 0 0 100 0 | 0 0 1 99 |
| 0711_router-f_esp32s3-f※ | 58 35 4 3 | 9 57 26 8 | 2 20 58 20 | 1 6 27 66 |
| 0714_atoms3-n_esp32s3-n | 89 10 1 0 | 8 68 24 0 | 2 11 65 22 | 0 0 3 97 |
| 0716_atoms3-f_esp32s3-n | 87 5 7 1 | 8 39 32 21 | 4 17 68 11 | 0 27 5 68 |
| 0720_atoms3-f_esp32s3-f | 100 0 0 0 | 1 98 1 0 | 0 1 86 13 | 0 2 9 89 |
| 0721_esp32s3-f_atoms3-n | 100 0 0 0 | 0 82 18 0 | 0 14 68 18 | 0 0 5 95 |
| 0721_esp32s3-n_atoms3-n | 100 0 0 0 | 1 46 13 40 | 0 8 65 27 | 0 22 26 52 |
| 0727_esp32s3-f_atoms3-f | 100 0 0 0 | 0 71 14 15 | 0 9 49 42 | 0 25 24 51 |
| 0803_router-n_atoms3-n | 95 4 1 0 | 2 85 12 1 | 0 9 64 27 | 0 0 1 99 |
| 0804_router-f_atoms3-n | 93 5 2 0 | 3 97 0 0 | 0 0 100 0 | 0 0 0 100 |
| 0806_router-f_atoms3-f | 88 12 0 0 | 4 93 1 2 | 0 0 88 12 | 0 0 20 80 |

混同行列の図：`figs/cm_<フォルダ名>_amplitude.png`
（注意：図の％は `machine_learning.py` のもとの書き方のまま、**predict の列ごと**に 100% になるよう計算している）

実行ログ：`logs_raw/<フォルダ名>.txt`

## 結果（ch 別に並べ替え）

上の表と同じ数値を、ch ごとにまとめて並べ直したもの（各グループ内は日付順）。ch は「結果（日付単位）」の注のとおり補ったもの。

### ch1

| フォルダ | 送信機 | 受信機 | ch | 正解率 | F1 |
|---|---|---|---|---|---|
| 0618_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | ch1 | 0.7900 | 0.7896 |
| 0622_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | ch1 | 0.8400 | 0.8379 |
| 0629_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | ch1 | 0.8600 | 0.8607 |
| 0709_machine_rpm_router-n_atoms3-n | router-n | esp32s3-n | ch1 | 0.8450 | 0.8376 |
| 0710_machine_rpm_router-f_atoms3-n | router-f | esp32s3-n | ch1 | 0.9925 | 0.9925 |
| 0711_machine_rpm_router-f_atoms3-f | router-f | esp32s3-f | ch1 | 0.5975 | 0.6037 |
| 0803_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | ch1 | 0.8575 | 0.8536 |
| 0804_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | ch1 | 0.9750 | 0.9749 |
| 0806_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | ch1 | 0.8725 | 0.8727 |

### ch11

| フォルダ | 送信機 | 受信機 | ch | 正解率 | F1 |
|---|---|---|---|---|---|
| 0630_machine_rpm__atoms3-n_atoms3-n | atoms3-n | atoms3-n | ch11 | 0.7575 | 0.7553 |
| 0630_machine_rpm_atoms3-f_atoms3-n | atoms3-f | atoms3-n | ch11 | 0.5175 | 0.5153 |
| 0703_machine_rpm_atoms3-f_atoms3-f | atoms3-f | atoms3-f | ch11 | 0.6875 | 0.6925 |
| 0706_machine_rpm_esp32s3-f_esp32s3-n | esp32s3-f | esp32s3-n | ch11 | 0.5175 | 0.5162 |
| 0706_machine_rpm_esp32s3-n_esp32s3-n | esp32s3-n | esp32s3-n | ch11 | 0.5675 | 0.5663 |
| 0707_machine_rpm_esp32s3-f_esp32s3-f | esp32s3-f | esp32s3-f | ch11 | 0.3775 | 0.3796 |
| 0714_machine_rpm_atoms3-n_esp32s3-n | atoms3-n | esp32s3-n | ch11 | 0.7975 | 0.7934 |
| 0716_machine_rpm_atoms3-f_esp32s3-n | atoms3-f | esp32s3-n | ch11 | 0.6550 | 0.6518 |
| 0720_machine_rpm_atoms3-f_esp32s3-f | atoms3-f | esp32s3-f | ch11 | 0.9325 | 0.9322 |
| 0721_machine_rpm_esp32s3-f_atoms3-n | esp32s3-f | atoms3-n | ch11 | 0.8625 | 0.8602 |
| 0721_machine_rpm_esp32s3-n_atoms3-n | esp32s3-n | atoms3-n | ch11 | 0.6575 | 0.6575 |
| 0727_machine_rpm_esp32s3-f_atoms3-f | esp32s3-f | atoms3-f | ch11 | 0.6775 | 0.6768 |

## 結果（送信機別に並べ替え）

上の表と同じ数値を、送信機の機種ごとにまとめて並べ直したもの（各グループ内は日付順）。

### 送信機：router

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0618_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.7900 | 0.7896 |
| 0622_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.8400 | 0.8379 |
| 0629_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8600 | 0.8607 |
| 0709_machine_rpm_router-n_atoms3-n | router-n | esp32s3-n | 0.8450 | 0.8376 |
| 0710_machine_rpm_router-f_atoms3-n | router-f | esp32s3-n | 0.9925 | 0.9925 |
| 0711_machine_rpm_router-f_atoms3-f | router-f | esp32s3-f | 0.5975 | 0.6037 |
| 0803_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.8575 | 0.8536 |
| 0804_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.9750 | 0.9749 |
| 0806_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8725 | 0.8727 |

### 送信機：atoms3

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0630_machine_rpm__atoms3-n_atoms3-n | atoms3-n | atoms3-n | 0.7575 | 0.7553 |
| 0630_machine_rpm_atoms3-f_atoms3-n | atoms3-f | atoms3-n | 0.5175 | 0.5153 |
| 0703_machine_rpm_atoms3-f_atoms3-f | atoms3-f | atoms3-f | 0.6875 | 0.6925 |
| 0714_machine_rpm_atoms3-n_esp32s3-n | atoms3-n | esp32s3-n | 0.7975 | 0.7934 |
| 0716_machine_rpm_atoms3-f_esp32s3-n | atoms3-f | esp32s3-n | 0.6550 | 0.6518 |
| 0720_machine_rpm_atoms3-f_esp32s3-f | atoms3-f | esp32s3-f | 0.9325 | 0.9322 |

### 送信機：esp32s3

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0706_machine_rpm_esp32s3-f_esp32s3-n | esp32s3-f | esp32s3-n | 0.5175 | 0.5162 |
| 0706_machine_rpm_esp32s3-n_esp32s3-n | esp32s3-n | esp32s3-n | 0.5675 | 0.5663 |
| 0707_machine_rpm_esp32s3-f_esp32s3-f | esp32s3-f | esp32s3-f | 0.3775 | 0.3796 |
| 0721_machine_rpm_esp32s3-f_atoms3-n | esp32s3-f | atoms3-n | 0.8625 | 0.8602 |
| 0721_machine_rpm_esp32s3-n_atoms3-n | esp32s3-n | atoms3-n | 0.6575 | 0.6575 |
| 0727_machine_rpm_esp32s3-f_atoms3-f | esp32s3-f | atoms3-f | 0.6775 | 0.6768 |

## 結果（受信機別に並べ替え）

上の表と同じ数値を、受信機の機種ごとにまとめて並べ直したもの（各グループ内は日付順）。

### 受信機：atoms3

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0618_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.7900 | 0.7896 |
| 0622_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.8400 | 0.8379 |
| 0629_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8600 | 0.8607 |
| 0630_machine_rpm__atoms3-n_atoms3-n | atoms3-n | atoms3-n | 0.7575 | 0.7553 |
| 0630_machine_rpm_atoms3-f_atoms3-n | atoms3-f | atoms3-n | 0.5175 | 0.5153 |
| 0703_machine_rpm_atoms3-f_atoms3-f | atoms3-f | atoms3-f | 0.6875 | 0.6925 |
| 0721_machine_rpm_esp32s3-f_atoms3-n | esp32s3-f | atoms3-n | 0.8625 | 0.8602 |
| 0721_machine_rpm_esp32s3-n_atoms3-n | esp32s3-n | atoms3-n | 0.6575 | 0.6575 |
| 0727_machine_rpm_esp32s3-f_atoms3-f | esp32s3-f | atoms3-f | 0.6775 | 0.6768 |
| 0803_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.8575 | 0.8536 |
| 0804_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.9750 | 0.9749 |
| 0806_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8725 | 0.8727 |

### 受信機：esp32s3

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0706_machine_rpm_esp32s3-f_esp32s3-n | esp32s3-f | esp32s3-n | 0.5175 | 0.5162 |
| 0706_machine_rpm_esp32s3-n_esp32s3-n | esp32s3-n | esp32s3-n | 0.5675 | 0.5663 |
| 0707_machine_rpm_esp32s3-f_esp32s3-f | esp32s3-f | esp32s3-f | 0.3775 | 0.3796 |
| 0709_machine_rpm_router-n_atoms3-n | router-n | esp32s3-n | 0.8450 | 0.8376 |
| 0710_machine_rpm_router-f_atoms3-n | router-f | esp32s3-n | 0.9925 | 0.9925 |
| 0711_machine_rpm_router-f_atoms3-f | router-f | esp32s3-f | 0.5975 | 0.6037 |
| 0714_machine_rpm_atoms3-n_esp32s3-n | atoms3-n | esp32s3-n | 0.7975 | 0.7934 |
| 0716_machine_rpm_atoms3-f_esp32s3-n | atoms3-f | esp32s3-n | 0.6550 | 0.6518 |
| 0720_machine_rpm_atoms3-f_esp32s3-f | atoms3-f | esp32s3-f | 0.9325 | 0.9322 |

## 結果（配置別に並べ替え）

上の表と同じ数値を、送信機・受信機の -n / -f の組み合わせごとにまとめて並べ直したもの（各グループ内は日付順）。

### 送信機 -n・受信機 -n

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0618_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.7900 | 0.7896 |
| 0630_machine_rpm__atoms3-n_atoms3-n | atoms3-n | atoms3-n | 0.7575 | 0.7553 |
| 0706_machine_rpm_esp32s3-n_esp32s3-n | esp32s3-n | esp32s3-n | 0.5675 | 0.5663 |
| 0709_machine_rpm_router-n_atoms3-n | router-n | esp32s3-n | 0.8450 | 0.8376 |
| 0714_machine_rpm_atoms3-n_esp32s3-n | atoms3-n | esp32s3-n | 0.7975 | 0.7934 |
| 0721_machine_rpm_esp32s3-n_atoms3-n | esp32s3-n | atoms3-n | 0.6575 | 0.6575 |
| 0803_machine_rpm_router-n_atoms3-n | router-n | atoms3-n | 0.8575 | 0.8536 |

### 送信機 -f・受信機 -n

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0622_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.8400 | 0.8379 |
| 0630_machine_rpm_atoms3-f_atoms3-n | atoms3-f | atoms3-n | 0.5175 | 0.5153 |
| 0706_machine_rpm_esp32s3-f_esp32s3-n | esp32s3-f | esp32s3-n | 0.5175 | 0.5162 |
| 0710_machine_rpm_router-f_atoms3-n | router-f | esp32s3-n | 0.9925 | 0.9925 |
| 0716_machine_rpm_atoms3-f_esp32s3-n | atoms3-f | esp32s3-n | 0.6550 | 0.6518 |
| 0721_machine_rpm_esp32s3-f_atoms3-n | esp32s3-f | atoms3-n | 0.8625 | 0.8602 |
| 0804_machine_rpm_router-f_atoms3-n | router-f | atoms3-n | 0.9750 | 0.9749 |

### 送信機 -f・受信機 -f

| フォルダ | 送信機 | 受信機 | 正解率 | F1 |
|---|---|---|---|---|
| 0629_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8600 | 0.8607 |
| 0703_machine_rpm_atoms3-f_atoms3-f | atoms3-f | atoms3-f | 0.6875 | 0.6925 |
| 0707_machine_rpm_esp32s3-f_esp32s3-f | esp32s3-f | esp32s3-f | 0.3775 | 0.3796 |
| 0711_machine_rpm_router-f_atoms3-f | router-f | esp32s3-f | 0.5975 | 0.6037 |
| 0720_machine_rpm_atoms3-f_esp32s3-f | atoms3-f | esp32s3-f | 0.9325 | 0.9322 |
| 0727_machine_rpm_esp32s3-f_atoms3-f | esp32s3-f | atoms3-f | 0.6775 | 0.6768 |
| 0806_machine_rpm_router-f_atoms3-f | router-f | atoms3-f | 0.8725 | 0.8727 |

## 再現の手順

```
python convert_txt_to_npy.py 0806 raw
python machine_learning.py <フォルダ名> amplitude
```

## 考察

（本人が書く）

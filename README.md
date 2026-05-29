# あつまれ高専の森

高専女子の部が企画する「あつまれ高専の森」に関連する企画・ツールをまとめたリポジトリ。

## ファイル構成

```
kosen-forest/
├── README.md              # このファイル
├── qr-app/                # QRアプリ企画
│   ├── README.md          # 企画書（QRで島・建物を配置し画像生成するアプリ）
│   └── assets/            # 企画用の画像素材
│       ├── イメージ図.afdesign
│       ├── all_parts.png
│       ├── all_parts_aligned.png
│       ├── island_only.png
│       ├── islang_sea_sky.png
│       ├── apple_tree_transparent.png
│       ├── pond_transparent.png
│       └── mqr1.png 〜 mqr4.png   # マイクロQRサンプル
└── guruguru-gears/        # ぐるぐる歯車の展示企画
    ├── plan.md            # 設計方針・諸元をまとめた企画書
    ├── pitch_calc.py      # 歯車の組合せごとの中心間距離（ピッチ）を算出
    └── board_calc.py      # 土台の計算用スクリプト（作成中）
```

## 各企画の概要

### qr-app — QRアプリ企画

島や建物の素材にマイクロQRを貼り付け、配置すると種類と相対位置が読み取れる。
読み取った相対位置をもとにアプリで画像を生成し、ダウンロード・壁紙化・印刷ができる。
詳細は [qr-app/README.md](./qr-app/README.md) を参照。

### guruguru-gears — ぐるぐる歯車

3Dプリントした歯車を組み合わせて回せる、子供向けの展示物。
磁性ステンレス鋼板を土台に、磁石付きの軸土台を格子状に配置して歯車を噛み合わせる。
設計方針・諸元・未決事項は [guruguru-gears/plan.md](./guruguru-gears/plan.md) を参照。

# flet-tools

[Flet](https://flet.dev) と [Flutter](https://flutter.dev) のパッケージを置くリポジトリです。Flet の拡張と、
Flet のアプリで使う部品はパッケージごとに PyPI に、Flet を使わない Flutter の部品は `flutter/` に置いて
pub.dev に出します。どれも MIT です。写して使う雛形と文書は [recipes/](recipes/) にあります。

| パッケージ | 中身 | PyPI |
|---|---|---|
| [flet-printing](flet-printing/) | Flet のアプリから、印刷の画面、共有の画面、PDF の下見を出す(Flutter の printing を包む) | [flet-printing](https://pypi.org/project/flet-printing/) |
| [flet-gpumap](flet-gpumap/) | GPU で格子データ(気象の予報など)を地図に描く Flet の拡張 | [flet-gpumap](https://pypi.org/project/flet-gpumap/) |

## Flutter の部品(flutter/)

Flet を使わない Flutter のアプリでも使える Dart のパッケージです。まだありません。

## 雛形と文書(recipes/)

PyPI には出しません。使うアプリのリポジトリに写して、名前と道を合わせて使います。

| 雛形 | 中身 |
|---|---|
| [flet-windows-release](recipes/flet-windows-release/) | Flet のアプリの Windows 版を GitHub Actions で組み立て、git のタグの版で Release に載せる。重い import の間に先に出す起動の待ち画面も |

## この部品で作ったアプリ

- [AIseed Weather](https://weather.time-j.net/app/)([aiseed-dev/weather](https://github.com/aiseed-dev/weather)):
  Flet で作った、気象の予報を見るデスクトップアプリです。
  - 地図は、flet-gpumap の前身の flet-gpufield で描いています。flet-gpumap に切り替える予定です。
  - recipes/flet-windows-release は、このアプリの Windows 版の配り方から作りました。
- office の見本 [sample/flet_print](https://github.com/aiseed-dev/office/tree/main/sample/flet_print):
  officework で作った PDF を、flet-printing で印刷します。

## 関連

- [flet-office](https://github.com/aiseed-dev/office/tree/main/flet-office)([PyPI](https://pypi.org/project/flet-office/)、
  [図での紹介](https://github.com/aiseed-dev/office/blob/main/docs/ja/flet-office-intro.adoc)):
  Flet のアプリに、文書(docx・odt・adoc)、表計算(xlsx・ods・csv)、書き込める帳票を、印刷と同じ見た目で
  表示する部品(Doc・Sheet・Form)です。[aiseed-dev/office](https://github.com/aiseed-dev/office) にあり、
  ライセンスは AGPL-3.0-or-later です(このリポジトリの MIT とは違います)。

Flet・Flutter の物でないパッケージ(cf-publish、nc4rs など)は [aiai-tools](https://github.com/aiseed-dev/aiai-tools)
の packages/ に置きます。会社や団体のためのスキルも aiai-tools、個人のための物は
[aiai](https://github.com/aiseed-dev/aiai) にあります。

## 提案（まだ作っていない物）

| 提案 | 何 | 出どころ |
|---|---|---|
| [flet-svg / flet-chart](proposals/flet-svg.md) | 字も描く SVG の部品（jovial_svg を包む）と、グラフの部品（fl_chart を包む） | seed の天気の画面（2026-11-07）。Flet の Image は SVG の文字を描かない |

## 公開

`<パッケージ>-v<版>` のタグ(たとえば `flet-gpumap-v0.1.0`)を push すると、
`.github/workflows/publish-<パッケージ>.yml` が、そのフォルダーを組んで PyPI に出します。タグの版と、
組んだ物の版が違うときは止まります。PyPI の側には、パッケージごとに、このリポジトリのワークフローを
Trusted Publishing として登録します。

## 確かめ

[checks/check.py](checks/check.py) が、試しのアプリ [checks/app](checks/app/) を `flet build linux` で組み、
Python の読み込みと、Dart の `flutter analyze`(`test/` があれば `flutter test`)を通します。GitHub Actions の
`check.yml` が、main への push、プルリクエスト、毎週月曜の朝に、最新の Flet でこれを動かします。手元では:

```bash
python checks/check.py   # 全部。build、python、dart の一部だけも選べる
```

| パッケージ | 対応する Flet |
|---|---|
| flet-gpumap | 1.0.4 から 1.x(1.1 と 1.2 で確かめた) |
| flet-printing | 0.3.1 は 1.1 から(1.1 と 1.2 で確かめた)。0.3.0 は Linux で組むと起動しない(printing 5.16 のため)。0.2.0 は 0.85 |

## ライセンス

MIT([LICENSE](LICENSE))。recipes/ も同じです。

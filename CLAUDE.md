# このリポジトリで作業するときの決まり

flet-tools は、Flet と Flutter のパッケージを置くリポジトリです(Flet の拡張、Flet のアプリで使う部品、
Flet を使わない Flutter の部品。Flutter の部品は 2026-12-12 に発注者が足した)。Flet・Flutter の
物でないパッケージは、ここには置かず、aiai-tools(aiseed-dev/aiai-tools の packages/)に置きます
(2026-10-18 に発注者が決めた)。新しいパッケージの相談が来て Flet・Flutter の物でなければ、aiai-tools の
セッションに回します。会社や団体のためのスキルも aiai-tools に置きます(2026-10-16 に発注者が決めた)。
書き方と作業の進め方は aiai-tools の CLAUDE.md と同じで、ここには違う所だけを書きます。

- Flet のパッケージ(PyPI に出す)は、一番上のフォルダーに 1 つずつ置く。どれも MIT
- Flutter の部品(Flet を使わない Dart のパッケージ。pub.dev に出す)は `flutter/<名前>/` に置く。名前は
  pub.dev の名前(小文字と _)。これも MIT。pub.dev は CHANGELOG.md と LICENSE を求めるので、必ず置く。
  試験は `flutter test`(test/ に置く)。公開は下の「Flutter の部品を pub.dev に出す」
- パッケージでない、写して使う雛形と文書は `recipes/<名前>/` に置く(2026-10-18 に発注者が決めた)。
  PyPI には出さない。これも MIT。試験は標準ライブラリの unittest で、そのフォルダーの中で動かす
- 公開はパッケージごと。タグは `<パッケージ>-v<版>`、ワークフローは `.github/workflows/publish-<パッケージ>.yml`
- 版を上げたら、そのパッケージの CHANGELOG.md(あれば)を直す
- 試験は、パッケージのフォルダーの中で動かす
- まとめての確かめは `python checks/check.py`(引数なしで全部。入っている Flet で、試しのアプリ
  checks/app を flet build linux で組み、Python の読み込み、Dart の flutter analyze と flutter test)。
  GitHub では check.yml が、main への push、プルリクエスト、毎週月曜の朝に最新の Flet で同じ物を動かす。
  Flet の拡張を足したら checks/app にも並べ、check.py の APP_MARKS に印を足す。aiai-tools の
  checks/check.py も同じ決まりで作ってある(呼び方 `check.py [what ...]`、引数なしで全部、動かす前に
  `$ コマンド   (場所)`、失敗しても続けて最後の行は「全部通った」か「通らなかった: …」、終わりのコード 0 か 1、
  外の道具の道は引数と環境変数、出た物はリポジトリに残さない、check.yml は同じ時に動く)。この決まりを
  変えるときは、aiai-tools の管理者に知らせる(向こうも同じ取り決め。2026-12-12)
- ダウンロード(pip、conda、cargo、npm、Flutter の SDK と pub)は、名前、出どころ、大きさを伝えて許しを得てからにする
- push、タグの push(公開)は、発注者に頼まれたらする。頼まれなければコミットまでで止める。頼まれたのは
  その件だけで、次の件にはまた頼まれてからにする(2026-12-26 に発注者が決めた)。PyPI と pub.dev での
  登録(Trusted Publishing、Automated publishing)は発注者のアカウントでするので、発注者がする。
  コミットは触ったファイルだけを名前で指定する
- 秘密の値(PyPI のトークンなど)は、依頼にもリポジトリにも入れない

## Flutter の部品を pub.dev に出す

まだ 1 つも無い。最初の物を入れるときに、次のとおりにする。

- 最初の版だけは、pub.dev の決まりで手で出す(`flutter pub publish`。発注者のアカウントで)
- 2 つ目の版からはタグで出す。pub.dev の Admin → Automated publishing で、リポジトリ `aiseed-dev/flet-tools`、
  タグの形 `<名前>-v{{version}}` を登録する(発注者)。ワークフローは `.github/workflows/publish-<名前>.yml`。
  dart-lang/setup-dart の出来合いの publish.yml は Dart だけの物なので使わず、`dart-lang/setup-dart@v1`
  (pub.dev への認証)、`subosito/flutter-action@v2`、`flutter pub publish --force` の順にする。
  `permissions: id-token: write` が要る
- タグの版と pubspec.yaml の version が違うと、pub.dev が受け付けない

## 移した元(2026-10-16)

- flet-gpumap: aiseed-dev/aiai-tools の packages/(fe64259)

どれも履歴は写していない。前のリポジトリは、移った先を README に書いてからアーカイブにする(発注者がする)。
PyPI の Trusted Publishing は、このリポジトリに登録し直す。

cf-publish(aiseed-dev/cf-publish の 1cf9111)と nc4rs(aiai-tools の packages/ の fe64259)も一度ここに
移したが、Flet の物ではないので、2026-10-18 に発注者の指示で aiai-tools に返した(aiai-tools のセッションが
引き取る)。ここには残さない。

flet-printing は、2026-10-18 に発注者の指示で、aiseed-dev/flet-printing(ff15e40)の履歴ごと取り込んだ
(6 つのコミットを flet-printing/ の下に移して merge。タグ v0.2.0 は取り込んでいない。GitHub の元には残る)。
手元の ~/dev/flet-printing は消した。これからは、ここだけで直す。

## 公開の様子(2026-12-26 時点)

- flet-gpumap 0.1.0 を PyPI に出した(2026-11-08、タグ flet-gpumap-v0.1.0 で publish-flet-gpumap.yml が
  出した)。Trusted Publishing は発注者が登録した。GitHub の environment `pypi` は、最初の実行で GitHub が作った
  知らせた先: 「Weather アプリ開発」(2026-11-08)、aiai-tools の管理者(2026-12-12。packages/flet-gpumap と
  publish-flet-gpumap.yml を消した、d34458d)。まだ知らせていない: 「aiaiの管理者」(aiai の紹介ページに
  パッケージの節を足す)
- flet-printing 0.3.0(Flet 1.1)を PyPI に出した(2026-11-08、タグ flet-printing-v0.3.0)。PdfPreview の
  画面は発注者が見て確かめた。Publishing には前のリポジトリの登録(aiseed-dev/flet-printing、publish.yml)が
  まだ残っている。前のリポジトリをアーカイブにするときに消す(発注者)
- 動いたら、GitHub の aiseed-dev/flet-printing の README に移った先を書いてアーカイブにする(発注者)
- flet-printing 0.3.1 を PyPI に出した(2026-12-26、タグ flet-printing-v0.3.1。発注者に頼まれて push と
  タグを打った)。printing 5.16.0(2026-12-18)で、Linux で組んだアプリが起動しなくなったため、printing を
  5.15 に留めた。printing 5.16 は PDFium を libpdfium_printing.so(中の名前は libpdfium.so)として同梱し、
  Flet の Linux の雛形は同梱物をアプリ本体につなぐので、本体が libpdfium.so を探して止まる(Flet 1.1 も
  1.2 も同じ)。Flet か printing で直ったら、留めを外す。printing 6.0.0 は material_ui に移った
  (material_ui ^1.13.0)ので、そのときに PdfPreview を包んでいる Flutter 本体の Material も外せる
- Flet 1.2.0(2026-12-24、Flutter 3.50.4)で、2 つの拡張とも確かめた(2026-12-26、手元)。check.yml は
  アプリを組むだけで動かさないので、起動しない件は GitHub の check では見つからなかった

weather(「Weather アプリ開発」のセッション)からの部品(2026-10-18 に相談して決めた):

- Windows 版の配り方と起動の待ち画面は、recipes/flet-windows-release に入れた。weather の AGPL の物を、
  著作者の発注者が MIT で出すと決めた。weather 側は写しのままで、元の雛形の場所を一行書く
- 時系列のグラフ(canvas_timeseries)は、weather 側で切り離してから、パッケージとしてここに入れる。
  発注者の指示を待つ
- 利用台数の記録(usage_report)は kaiseki とセットなので、ここには入れない(weather に置いたまま)
- README の「この部品で作ったアプリ」に AIseed Weather を載せた。weather の main は今 flet-gpufield を使っている。
  flet-gpumap に切り替えたら、README の書き方を直す

パッケージごとの覚え書き:

- flet-gpumap: weather の flet-gpufield から改名(Python と Dart のパッケージ名、シェーダーの道)。部品の名前
  GpuField はそのまま。weather の動く地図で、Linux と Web の組み立てと Web での表示を確かめた(2026-10-14)
- flet-printing: PyPI の 0.2.0(Flet 0.85 用)。0.3.0 で Flet 1.1 に合わせた。0.3.1 で printing を 5.15 に留めた。使っている所: officework の sample/flet_insatsu、office の sample/flet_print(README の「この部品で作ったアプリ」に載せた)、pykobo の README。README の「関連」に flet-office(office リポジトリ、AGPL。flet-tools の部品は使っていない)を載せた(2026-12-27、office の管理者に聞いた。版の番号と「移す予定」は書かない)

<div align="center">

[English](../../README.md) · [简体中文](../../docs/i18n/README.zh-CN.md) · [繁體中文](../../docs/i18n/README.zh-TW.md) · **日本語** · [한국어](../../docs/i18n/README.ko.md) · [Français](../../docs/i18n/README.fr.md) · [Português (BR)](../../docs/i18n/README.pt-BR.md) · [Español](../../docs/i18n/README.es.md) · [Türkçe](../../docs/i18n/README.tr.md) · [Bahasa Indonesia](../../docs/i18n/README.id.md) · [Deutsch](../../docs/i18n/README.de.md)

# 百变动画屋 · Anime Studio

**自分のキャラクターと100種類の画風を組み合わせて、コードや動画生成モデルで短編アニメを作れます。**

[**ギャラリーを開く**](https://jasonlee16888.github.io/animation-styles/?lang=en) · [100種類の画風を見る](../../docs/catalog.md) · [オフライン画廊](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [スキルをインストール](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.zip) · [1080p 版](https://github.com/jasonlee16888/animation-styles/releases/latest/download/yesterdays-post-1080p.mp4)

**[▶ 日本語 · 8 s](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [108の声を試聴](https://jasonlee16888.github.io/animation-styles/?lang=en#voices) · [中国語のナレーション](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)**

</div>

| [▶ 昨日への手紙 · 72 s](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [▶ 雲の橋を越えて · 9 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| :---: | :---: |
| [![昨日への手紙](../../docs/assets/yesterdays-post.gif)](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [![雲の橋を越えて](../../docs/assets/cloud-bridge.gif)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| [B03 · Lilac Orbit](../../docs/styles/B.md#b03) | [H01 · Layered Papercut](../../docs/styles/H.md#h01) |
| [絵コンテと制作データ](../../examples/lilac-orbit/README.md) · [ZIP](https://github.com/jasonlee16888/animation-styles/releases/latest/download/lilac-orbit-source.zip) · [SRT](../../examples/lilac-orbit/en.srt) | [シーンのコード](../../examples/paper_flight.py) |

配達員に届いたのは、自分の筆跡で書かれた手紙。その手紙を書き始めるまで、あと4分。もう一本の短編では、紙の鶴が何層にも重なる風切羽を広げて渓谷を渡ります。

## 最初の短編を作る

画廊をダウンロードしてブラウザーで開くと、サンプルの全24カットを読み込んで編集できます。制作を始めるには下のコマンドでスキルを追加します。手動の場合は、解凍後の `animation-styles` フォルダーを丸ごとスキル用のディレクトリに置きます。

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

> animation-styles の H01 を使い、切り絵を重ねた8秒のアニメをコードで作ってください。白猫のルナは左耳の先だけが黒く、額に真鍮のゴーグル、足に青い長靴。ルナが落ち葉を持ち上げると紙の舟が動き出し、濡れたテントウムシが3匹乗り込みます。紙の繊維、影、ルナの特徴を最後まで統一し、MP4 と編集用のソースを納品してください。

## キャラクターごとに声を設定 · v1.2.0

**[108の声を試聴](https://jasonlee16888.github.io/animation-styles/?lang=en#voices)** · [中国語](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-zh) · [日本語](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [英語](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-en) · [中国語のナレーション](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)

8秒間の同じ場面で音声を切り替えられます。日本語版は中国語字幕付きです。「Edit this dub」で台詞と翻訳字幕を別々に編集できます。口が動くのは画面内で話しているキャラクターだけです。心の声やナレーションでは口を動かしません。

中国語100種、日本語5種、英語3種の声を試聴できます。画風を変えても役ごとの声の設定は残ります。ローカル音声合成、録音済みの台詞、23のクラウドAPIに対応。ブラウザーで試聴し、設定を書き出します。クラウドでの生成には認証情報が必要で、料金が発生する場合があります。

[吹き替えと口の動き](../../skills/animation-styles/references/voices.md) · [音声合成API](../../skills/animation-styles/references/speech-providers.md) · [3言語の比較動画](https://github.com/jasonlee16888/animation-styles/releases/latest/download/luna-voices.mp4)

## 同じ動きを違う画風で比べる

風に舞う手紙をつかむ一瞬を、紙、粘土、墨で表現するとどう変わるでしょうか。画像から線、光、構図、動き、配色とプロンプトを確認できます。各画風に2枚、合計200枚の参考画があります。

| [A01](../../docs/styles/A.md#a01) | [B03](../../docs/styles/B.md#b03) | [C02](../../docs/styles/C.md#c02) | [D04](../../docs/styles/D.md#d04) | [E01](../../docs/styles/E.md#e01) |
| :---: | :---: | :---: | :---: | :---: |
| [![Hand-Painted Cinema](../../docs/assets/tiles/A01-proof.webp)](../../docs/styles/A.md#a01) | [![Lilac Orbit](../../docs/assets/tiles/B03-proof.webp)](../../docs/styles/B.md#b03) | [![Graphic 2D Action](../../docs/assets/tiles/C02-proof.webp)](../../docs/styles/C.md#c02) | [![Ultramarine Tide](../../docs/assets/tiles/D04-proof.webp)](../../docs/styles/D.md#d04) | [![Dry-Ink Print](../../docs/assets/tiles/E01-proof.webp)](../../docs/styles/E.md#e01) |
| Hand-Painted Cinema | Lilac Orbit | Graphic 2D Action | Ultramarine Tide | Dry-Ink Print |

| [F04](../../docs/styles/F.md#f04) | [G05](../../docs/styles/G.md#g05) | [H01](../../docs/styles/H.md#h01) | [H04](../../docs/styles/H.md#h04) | [I09](../../docs/styles/I.md#i09) |
| :---: | :---: | :---: | :---: | :---: |
| [![Flat Geometry](../../docs/assets/tiles/F04-proof.webp)](../../docs/styles/F.md#f04) | [![Brass Rubber Hose](../../docs/assets/tiles/G05-proof.webp)](../../docs/styles/G.md#g05) | [![Layered Papercut](../../docs/assets/tiles/H01-proof.webp)](../../docs/styles/H.md#h01) | [![Clay Bas-Relief](../../docs/assets/tiles/H04-proof.webp)](../../docs/styles/H.md#h04) | [![Expressive Ink](../../docs/assets/tiles/I09-proof.webp)](../../docs/styles/I.md#i09) |
| Flat Geometry | Brass Rubber Hose | Layered Papercut | Clay Bas-Relief | Expressive Ink |

**[100種類の画風を見る →](../../docs/catalog.md)** · [オフライン画廊 · HTML](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html)

## 画風を変えてもキャラクターはそのまま

カードには最大3人分の名前、特徴と任意の PNG または JPEG を保存できます。絵コンテの JSON はテキストのみで、元画像はカードに保存されます。9種類の動画 API がキャラクター画像に対応しています。外見、画風、最初のフレームの構図を別々に指定できます。

ルナのカードと3カットの物語 · [cast.en.json](../../skills/animation-styles/examples/luna/cast.en.json) · [film.en.json](../../skills/animation-styles/examples/luna/film.en.json) · [B03 × 24](../../examples/lilac-orbit/film.en.json)

画廊のプレーヤーで「One cat, three styles」を選ぶと、一時停止したまま画風を比べられます。3本ともコードで制作しました。3カットを読み込んでキャラクターを変え、シーンのコードを調整するか、動画生成のリクエストを作成してください。

| H01 · Layered Papercut | B03 · Lilac Orbit | H08 · Pixel Grid |
| :---: | :---: | :---: |
| [![Layered Papercut](../../skills/animation-styles/assets/films/luna-H01.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H01) | [![Lilac Orbit](../../skills/animation-styles/assets/films/luna-B03.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-B03) | [![Pixel Grid](../../skills/animation-styles/assets/films/luna-H08.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H08) |

[▶ 3本の比較 · 8 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [サンプルの描画](../../skills/animation-styles/examples/luna/README.md)

## 2つの制作方法

**[Code](../../skills/animation-styles/references/render.md)**

コーディング支援ツールに Python、Canvas、Remotion、Blender などで物語に合わせたシーンを作ってもらいます。16種類の連携先でコードや絵コンテの下書きもできます。コードは実行前に確認してください。内蔵のベクター機能は構図と動きの確認用です。

**[Video API](../../skills/animation-styles/references/providers.md)**

Kling、HappyWan、Wan、Seedance、Vidu、Veo、MiniMax など、同一サービスの別バージョンを含む28種類の動画 API に対応。リクエストをプレビューし、画像の役割を確認してから1カットずつ送信します。

> 『昨日への手紙』は24カットで完成尺は72秒です。HappyWan の指定可能な秒数に合わせると、再生成を除くリクエストは計80秒です。画廊で両方の長さを確認できます。料金は各サービスでご確認ください。

## ローカルで試す

Python 3.9 以降でテキストのリクエストをオフラインで確認できます。レンダリングと映像のチェックには仮想環境に `requirements.txt` をインストールし、libx264 対応の FFmpeg と ffprobe にパスを通してください。

下記の操作では送信しません。実際の生成には認証情報と `--submit` が必要で、料金が発生する場合があります。オフラインのテストと模擬応答では有料アカウントの動作は確認できません。冒頭、動作の山場、カットの前後、ラストを参考画と照らし合わせてください。

```sh
git clone https://github.com/jasonlee16888/animation-styles.git
cd animation-styles/skills/animation-styles
python3 scripts/studio.py doctor
python3 scripts/studio.py voices
python3 scripts/studio.py dub --film examples/luna/dialogue.ja.json --line 1
python3 scripts/style.py show B03
python3 scripts/studio.py brief --film examples/luna/film.en.json --engine Remotion --width 1920 --fps 24
python3 scripts/studio.py prepare --film examples/luna/film.en.json --provider kling-omni --out luna-shots
python3 scripts/studio.py video --shot luna-shots/001.json --provider kling-omni
python3 scripts/studio.py video B03 "A lighthouse keeper catches a falling star" --provider happywan
```

## 制作ガイド

[スキル](../../skills/animation-styles/SKILL.md) · [キャラクター](../../skills/animation-styles/references/characters.md) · [絵コンテ](../../skills/animation-styles/references/directing.md) · [コード](../../skills/animation-styles/references/render.md) · [API 設定](../../skills/animation-styles/references/providers.md) · [テスト](../../docs/testing.md)

コード、文書、プロンプトは MIT ライセンスです。参考画とサンプル映像には別の条件があります。独自に制作した映像は、モデルと素材の利用条件の範囲で商用利用できます。

[MIT](../../LICENSE) · [Artwork / 图稿与示范影片](../../ARTWORK.md) · [GitHub Releases](https://github.com/jasonlee16888/animation-styles/releases) · [Issues](https://github.com/jasonlee16888/animation-styles/issues)

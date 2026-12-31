<div align="center">

[English](../../README.md) · [简体中文](../../docs/i18n/README.zh-CN.md) · **繁體中文** · [日本語](../../docs/i18n/README.ja.md) · [한국어](../../docs/i18n/README.ko.md) · [Français](../../docs/i18n/README.fr.md) · [Português (BR)](../../docs/i18n/README.pt-BR.md) · [Español](../../docs/i18n/README.es.md) · [Türkçe](../../docs/i18n/README.tr.md) · [Bahasa Indonesia](../../docs/i18n/README.id.md) · [Deutsch](../../docs/i18n/README.de.md)

# 百变动画屋 · Anime Studio

**帶著自己的角色，從 100 種畫風中挑一種，用程式或影片生成模型製作動畫短片。**

[**線上選畫風**](https://jasonlee16888.github.io/animation-styles/) · [瀏覽 100 種畫風](../../docs/catalog.md) · [下載離線畫廊](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [安裝 Skill](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.zip) · [下載 1080p 樣片](https://github.com/jasonlee16888/animation-styles/releases/latest/download/yesterdays-post-1080p.mp4)

**[▶ 日語對白 · 8 s](https://jasonlee16888.github.io/animation-styles/#dub-ja) · [試聽 108 種音色](https://jasonlee16888.github.io/animation-styles/#voices) · [純旁白](https://jasonlee16888.github.io/animation-styles/#dub-story)**

</div>

| [▶ 寄往昨天 · 72 s](https://jasonlee16888.github.io/animation-styles/#film) | [▶ 過雲橋 · 9 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| :---: | :---: |
| [![寄往昨天](../../docs/assets/yesterdays-post.gif)](https://jasonlee16888.github.io/animation-styles/#film) | [![過雲橋](../../docs/assets/cloud-bridge.gif)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| [B03 · 淡紫星航](../../docs/styles/B.md#b03) | [H01 · 层叠纸艺](../../docs/styles/H.md#h01) |
| [分鏡與專案](../../examples/lilac-orbit/README.md) · [ZIP](https://github.com/jasonlee16888/animation-styles/releases/latest/download/lilac-orbit-source.zip) · [SRT](../../examples/lilac-orbit/zh.srt) | [動畫原始碼](../../examples/paper_flight.py) |

郵差林遙收到一封自己寫的信。再過四分鐘，她才會寫下第一個字。在另一部短片裡，紙鶴拍動一層層剪出的飛羽，掠過山谷與雲橋。

## 製作第一部短片

先用瀏覽器開啟離線畫廊。在樣片播放器裡載入全部 24 個分鏡，就能逐鏡改寫劇情。要請程式助理製作影片，執行下方指令，或將安裝包解壓縮，把完整的 `animation-styles` 資料夾放入助理的技能目錄。

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

> 用百變動畫屋的 H01 層疊紙藝寫一部 8 秒動畫。白貓小滿的左耳尖有塊黑斑，額頭戴著銅框護目鏡，腳穿藍雨靴。她勾起枯葉，讓小紙船脫困，三隻濕透的瓢蟲趁機上船。全片保留紙張纖維、投影和角色特徵。交付 MP4 與可編輯的原始碼。

## 讓角色開口說話 · v1.2.0

**[試聽 108 種音色](https://jasonlee16888.github.io/animation-styles/#voices)** · [中文對白](https://jasonlee16888.github.io/animation-styles/#dub-zh) · [日語對白](https://jasonlee16888.github.io/animation-styles/#dub-ja) · [英語對白](https://jasonlee16888.github.io/animation-styles/#dub-en) · [純旁白](https://jasonlee16888.github.io/animation-styles/#dub-story)

在同一時間點切換三種語言，或改聽中文旁白。載入分鏡後可改台詞、聲音與翻譯字幕。只有畫面中正在說話的角色會動嘴，畫外音、內心獨白與旁白都不會帶動嘴型。

畫廊有 100 種中文、5 種日語與 3 種英語音色。角色換畫風也能保留聲音。可在本機合成、匯入錄音，或使用 23 個雲端介面。網頁提供試聽和匯出，雲端合成須設定金鑰，可能產生費用。

[配音與嘴型指南](../../skills/animation-styles/references/voices.md) · [語音介面](../../skills/animation-styles/references/speech-providers.md) · [下載三語比較影片](https://github.com/jasonlee16888/animation-styles/releases/latest/download/luna-voices.mp4)

## 同一個動作，不同的畫法

信差迎風接信，換成紙雕、黏土或水墨會是什麼樣子？點選圖片可查看線條、光影、運鏡、色票和提示詞。每種畫風有兩張參考原畫，共 200 張。

| [A01](../../docs/styles/A.md#a01) | [B03](../../docs/styles/B.md#b03) | [C02](../../docs/styles/C.md#c02) | [D04](../../docs/styles/D.md#d04) | [E01](../../docs/styles/E.md#e01) |
| :---: | :---: | :---: | :---: | :---: |
| [![手绘动画电影](../../docs/assets/tiles/A01-proof.webp)](../../docs/styles/A.md#a01) | [![淡紫星航](../../docs/assets/tiles/B03-proof.webp)](../../docs/styles/B.md#b03) | [![图形化 2D 动作](../../docs/assets/tiles/C02-proof.webp)](../../docs/styles/C.md#c02) | [![群青潮汐](../../docs/assets/tiles/D04-proof.webp)](../../docs/styles/D.md#d04) | [![干墨版画](../../docs/assets/tiles/E01-proof.webp)](../../docs/styles/E.md#e01) |
| 手绘动画电影 | 淡紫星航 | 图形化 2D 动作 | 群青潮汐 | 干墨版画 |

| [F04](../../docs/styles/F.md#f04) | [G05](../../docs/styles/G.md#g05) | [H01](../../docs/styles/H.md#h01) | [H04](../../docs/styles/H.md#h04) | [I09](../../docs/styles/I.md#i09) |
| :---: | :---: | :---: | :---: | :---: |
| [![扁平几何](../../docs/assets/tiles/F04-proof.webp)](../../docs/styles/F.md#f04) | [![铜印圆舞](../../docs/assets/tiles/G05-proof.webp)](../../docs/styles/G.md#g05) | [![层叠纸艺](../../docs/assets/tiles/H01-proof.webp)](../../docs/styles/H.md#h01) | [![黏土浅浮雕](../../docs/assets/tiles/H04-proof.webp)](../../docs/styles/H.md#h04) | [![水墨写意](../../docs/assets/tiles/I09-proof.webp)](../../docs/styles/I.md#i09) |
| 扁平几何 | 铜印圆舞 | 层叠纸艺 | 黏土浅浮雕 | 水墨写意 |

**[瀏覽 100 種畫風 →](../../docs/catalog.md)** · [下載離線畫廊 · HTML](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html)

## 換畫風，保留自己的角色

每張角色卡最多記錄 3 位角色。可以填寫名字與特徵，也能加入自己的 PNG 或 JPEG。分鏡 JSON 只包含文字，角色卡會保留原圖。9 個影片介面能直接接收角色圖。角色圖提供身分特徵，畫風圖說明材質，首幀決定開場構圖。

試用小滿的角色卡與三個分鏡 · [cast.zh.json](../../skills/animation-styles/examples/luna/cast.zh.json) · [film.zh.json](../../skills/animation-styles/examples/luna/film.zh.json) · [B03 × 24](../../examples/lilac-orbit/film.zh.json)

在畫廊開啟樣片，選擇同一角色的三種畫風。暫停播放再切換畫風，比較同一個動作。三段影片皆由程式繪製。載入三個分鏡後可換角色，再請助理修改繪製程式或建立新的影片請求。

| H01 · 层叠纸艺 | B03 · 淡紫星航 | H08 · 像素网格 |
| :---: | :---: | :---: |
| [![层叠纸艺](../../skills/animation-styles/assets/films/luna-H01.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-H01) | [![淡紫星航](../../skills/animation-styles/assets/films/luna-B03.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-B03) | [![像素网格](../../skills/animation-styles/assets/films/luna-H08.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-H08) |

[▶ 三版同步比較 · 8 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [算繪這個範例](../../skills/animation-styles/examples/luna/README.md)

## 兩種製作方式

**[程式動畫](../../skills/animation-styles/references/render.md)**

請程式助理依故事撰寫 Python、Canvas、Remotion 或 Blender 場景。另有 16 個寫作與程式介面可草擬分鏡或程式。執行前請先審閱原始碼。內建向量動畫可預演動作和構圖。

**[影片模型](../../skills/animation-styles/references/providers.md)**

支援可靈、HappyWan、通義萬相、Seedance、Vidu、Veo、海螺等 28 個影片 API，包含同一服務的不同版本。先預覽請求，核對圖片用途與片長，再逐鏡提交。

> 《寄往昨天》共有 24 鏡，剪輯後為 72 秒。若用 HappyWan 規劃，按各鏡支援的長度合計需請求 80 秒，另計重拍。畫廊會顯示兩個數字，實際收費依服務商而定。

## 在本機試用

Python 3.9 以上可離線預覽文字請求。要繪製畫面或逐鏡檢查，請在虛擬環境中安裝 `requirements.txt`，並確保可執行包含 libx264 的 FFmpeg 和 ffprobe。

下方指令只在本機執行。線上生成需設定金鑰並指定 `--submit`，可能產生費用。離線測試與模擬回應無法驗證付費帳號。請對照原畫逐一檢查開頭、動作高峰、剪接點與片尾。

```sh
git clone https://github.com/jasonlee16888/animation-styles.git
cd animation-styles/skills/animation-styles
python3 scripts/studio.py doctor
python3 scripts/studio.py voices
python3 scripts/studio.py dub --film examples/luna/dialogue.ja.json --line 1
python3 scripts/style.py show B03
python3 scripts/studio.py brief --film examples/luna/film.zh.json --engine Remotion --width 1920 --fps 24
python3 scripts/studio.py prepare --film examples/luna/film.zh.json --provider kling-omni --out luna-shots
python3 scripts/studio.py video --shot luna-shots/001.json --provider kling-omni
python3 scripts/studio.py video B03 "守塔人接住一顆墜落的小星星" --provider happywan
```

## 製作指南

[Skill 說明](../../skills/animation-styles/SKILL.md) · [自訂角色](../../skills/animation-styles/references/characters.md) · [分鏡與檢查](../../skills/animation-styles/references/directing.md) · [程式動畫](../../skills/animation-styles/references/render.md) · [模型設定](../../skills/animation-styles/references/providers.md) · [測試紀錄](../../docs/testing.md)

程式碼、文件與提示詞採用 MIT 授權。原畫與示範影音另行授權。自己獨立製作的影片可以商用，請同時遵守模型和素材的條款。

[MIT](../../LICENSE) · [Artwork / 图稿与示范影片](../../ARTWORK.md) · [GitHub Releases](https://github.com/jasonlee16888/animation-styles/releases) · [Issues](https://github.com/jasonlee16888/animation-styles/issues)

<div align="center">

[English](../../README.md) · [简体中文](../../docs/i18n/README.zh-CN.md) · [繁體中文](../../docs/i18n/README.zh-TW.md) · [日本語](../../docs/i18n/README.ja.md) · **한국어** · [Français](../../docs/i18n/README.fr.md) · [Português (BR)](../../docs/i18n/README.pt-BR.md) · [Español](../../docs/i18n/README.es.md) · [Türkçe](../../docs/i18n/README.tr.md) · [Bahasa Indonesia](../../docs/i18n/README.id.md) · [Deutsch](../../docs/i18n/README.de.md)

# 百变动画屋 · Anime Studio

**내 캐릭터와 100가지 화풍을 조합해 코드나 동영상 생성 모델로 단편 애니메이션을 만들어 보세요.**

[**갤러리 열기**](https://jasonlee16888.github.io/animation-styles/?lang=en) · [화풍 100가지](../../docs/catalog.md) · [오프라인 갤러리](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [스킬 설치](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.zip) · [1080p 다운로드](https://github.com/jasonlee16888/animation-styles/releases/latest/download/yesterdays-post-1080p.mp4)

**[▶ 일본어 · 8 s](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [목소리 108개 듣기](https://jasonlee16888.github.io/animation-styles/?lang=en#voices) · [중국어 내레이션](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)**

</div>

| [▶ 어제로 보낸 편지 · 72 s](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [▶ 구름다리를 건너 · 9 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| :---: | :---: |
| [![어제로 보낸 편지](../../docs/assets/yesterdays-post.gif)](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [![구름다리를 건너](../../docs/assets/cloud-bridge.gif)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| [B03 · Lilac Orbit](../../docs/styles/B.md#b03) | [H01 · Layered Papercut](../../docs/styles/H.md#h01) |
| [콘티와 제작 파일](../../examples/lilac-orbit/README.md) · [ZIP](https://github.com/jasonlee16888/animation-styles/releases/latest/download/lilac-orbit-source.zip) · [SRT](../../examples/lilac-orbit/en.srt) | [장면 코드](../../examples/paper_flight.py) |

우편 배달부가 자신의 필체로 쓴 편지를 받습니다. 그 편지를 쓰기까지는 아직 4분이 남았습니다. 두 번째 단편에서는 겹겹이 오린 종이 날개를 펼친 학이 계곡을 건넙니다.

## 첫 단편 만들기

오프라인 갤러리를 브라우저에서 열면 샘플 영상의 24개 컷을 불러와 수정할 수 있습니다. 코딩 도우미에게 제작을 맡기려면 아래 명령으로 설치하세요. 직접 설치할 때는 압축을 풀고 `animation-styles` 폴더 전체를 스킬 디렉터리에 넣으세요.

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

> animation-styles의 H01 종이 오리기 화풍으로 8초짜리 애니메이션을 코딩해 줘. 흰 고양이 루나는 왼쪽 귀 끝이 검고 이마에 황동 고글을 썼어. 파란 장화를 신은 루나가 낙엽을 들춰 종이배를 풀어 주면 물에 젖은 무당벌레 세 마리가 올라타. 종이의 결, 그림자와 루나의 특징을 끝까지 유지해 줘. MP4와 편집 가능한 소스 코드를 전달해 줘.

## 캐릭터마다 목소리 정하기 · v1.2.0

**[목소리 108개 듣기](https://jasonlee16888.github.io/animation-styles/?lang=en#voices)** · [중국어](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-zh) · [일본어](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [영어](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-en) · [중국어 내레이션](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)

같은 8초 장면에서 언어를 바꾸거나 내레이션을 들어 보세요. **Edit this dub**에서 대사와 번역 자막을 따로 수정할 수 있습니다. 화면 안에서 말하는 인물만 입을 움직이며, 속마음과 내레이션에는 입 모양이 적용되지 않습니다.

중국어 100개, 일본어 5개, 영어 3개 음색을 미리 들을 수 있습니다. 화풍을 바꿔도 캐릭터의 음성 설정은 유지됩니다. 로컬 합성, 녹음 파일, 클라우드 어댑터 23개를 지원합니다. 웹에서는 미리 듣고 설정을 내보냅니다. 클라우드 합성에는 인증이 필요하며 요금이 발생할 수 있습니다.

[더빙과 입 모양 안내](../../skills/animation-styles/references/voices.md) · [음성 API](../../skills/animation-styles/references/speech-providers.md) · [3개 언어 비교 영상](https://github.com/jasonlee16888/animation-styles/releases/latest/download/luna-voices.mp4)

## 한 장면을 여러 화풍으로 비교하기

바람에 날리는 편지를 잡는 순간을 종이, 점토, 먹으로 표현하면 어떻게 달라질까요? 이미지를 눌러 선, 조명, 구도, 움직임, 색상과 프롬프트를 확인하세요. 화풍마다 두 장씩 총 200장의 참고 그림이 있습니다.

| [A01](../../docs/styles/A.md#a01) | [B03](../../docs/styles/B.md#b03) | [C02](../../docs/styles/C.md#c02) | [D04](../../docs/styles/D.md#d04) | [E01](../../docs/styles/E.md#e01) |
| :---: | :---: | :---: | :---: | :---: |
| [![Hand-Painted Cinema](../../docs/assets/tiles/A01-proof.webp)](../../docs/styles/A.md#a01) | [![Lilac Orbit](../../docs/assets/tiles/B03-proof.webp)](../../docs/styles/B.md#b03) | [![Graphic 2D Action](../../docs/assets/tiles/C02-proof.webp)](../../docs/styles/C.md#c02) | [![Ultramarine Tide](../../docs/assets/tiles/D04-proof.webp)](../../docs/styles/D.md#d04) | [![Dry-Ink Print](../../docs/assets/tiles/E01-proof.webp)](../../docs/styles/E.md#e01) |
| Hand-Painted Cinema | Lilac Orbit | Graphic 2D Action | Ultramarine Tide | Dry-Ink Print |

| [F04](../../docs/styles/F.md#f04) | [G05](../../docs/styles/G.md#g05) | [H01](../../docs/styles/H.md#h01) | [H04](../../docs/styles/H.md#h04) | [I09](../../docs/styles/I.md#i09) |
| :---: | :---: | :---: | :---: | :---: |
| [![Flat Geometry](../../docs/assets/tiles/F04-proof.webp)](../../docs/styles/F.md#f04) | [![Brass Rubber Hose](../../docs/assets/tiles/G05-proof.webp)](../../docs/styles/G.md#g05) | [![Layered Papercut](../../docs/assets/tiles/H01-proof.webp)](../../docs/styles/H.md#h01) | [![Clay Bas-Relief](../../docs/assets/tiles/H04-proof.webp)](../../docs/styles/H.md#h04) | [![Expressive Ink](../../docs/assets/tiles/I09-proof.webp)](../../docs/styles/I.md#i09) |
| Flat Geometry | Brass Rubber Hose | Layered Papercut | Clay Bas-Relief | Expressive Ink |

**[화풍 100가지 →](../../docs/catalog.md)** · [오프라인 갤러리 · HTML](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html)

## 화풍을 바꿔도 캐릭터는 그대로

카드 하나에 최대 세 캐릭터의 이름과 특징을 저장하고 PNG나 JPEG를 추가할 수 있습니다. 콘티 JSON에는 글만 들어가고 카드에는 원본 이미지가 남습니다. 동영상 API 9종에서 캐릭터 이미지를 받습니다. 외모 참고 이미지, 화풍 참고 이미지, 첫 프레임의 구도를 구분해 주세요.

루나의 캐릭터 카드와 세 컷 이야기 · [cast.en.json](../../skills/animation-styles/examples/luna/cast.en.json) · [film.en.json](../../skills/animation-styles/examples/luna/film.en.json) · [B03 × 24](../../examples/lilac-orbit/film.en.json)

갤러리에서 One cat, three styles를 열고 일시 정지한 채 화풍을 바꿔 보세요. 세 영상은 코드로 제작했습니다. 세 컷을 불러와 캐릭터를 바꾼 뒤 코드를 수정하거나 새 동영상 요청을 작성하세요.

| H01 · Layered Papercut | B03 · Lilac Orbit | H08 · Pixel Grid |
| :---: | :---: | :---: |
| [![Layered Papercut](../../skills/animation-styles/assets/films/luna-H01.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H01) | [![Lilac Orbit](../../skills/animation-styles/assets/films/luna-B03.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-B03) | [![Pixel Grid](../../skills/animation-styles/assets/films/luna-H08.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H08) |

[▶ 세 영상 비교 · 8 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [예제 렌더링](../../skills/animation-styles/examples/luna/README.md)

## 두 가지 제작 방법

**[Code](../../skills/animation-styles/references/render.md)**

코딩 도우미가 Python, Canvas, Remotion, Blender 등으로 이야기에 맞는 장면을 구현합니다. 선택 가능한 16개 연동을 통해 코드나 콘티 초안을 받을 수도 있습니다. 코드는 검토 후 실행하세요. 내장 벡터 기능으로 동작과 구도를 미리 볼 수 있습니다.

**[Video API](../../skills/animation-styles/references/providers.md)**

Kling, HappyWan, Wan, Seedance, Vidu, Veo, MiniMax 등 총 28개 동영상 API 경로를 지원합니다. 같은 서비스의 다른 버전도 포함합니다. 요청을 미리 보고 이미지 용도를 확인한 뒤 한 컷씩 전송하세요.

> 〈어제로 보낸 편지〉는 24컷, 완성본은 72초입니다. HappyWan이 지원하는 길이에 맞춰 각 컷을 요청하면 재촬영을 제외하고 총 80초가 됩니다. 갤러리에서 두 시간을 모두 확인할 수 있습니다. 요금은 제공업체를 확인하세요.

## 내 컴퓨터에서 실행

Python 3.9 이상에서 텍스트 요청을 오프라인으로 미리 볼 수 있습니다. 렌더링과 프레임 검토에는 가상 환경에 `requirements.txt`를 설치하고 libx264가 포함된 FFmpeg와 ffprobe를 PATH에 추가하세요.

아래 명령은 유료 작업을 전송하지 않습니다. 실제 생성에는 인증 정보와 명시적인 `--submit`이 필요하며 비용이 발생할 수 있습니다. 오프라인 테스트와 모의 응답으로는 유료 계정의 동작을 확인할 수 없습니다. 시작, 주요 동작, 컷 전후와 마지막 프레임을 원화와 대조하세요.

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

## 제작 안내

[스킬](../../skills/animation-styles/SKILL.md) · [캐릭터](../../skills/animation-styles/references/characters.md) · [콘티 편집](../../skills/animation-styles/references/directing.md) · [코드](../../skills/animation-styles/references/render.md) · [API 설정](../../skills/animation-styles/references/providers.md) · [테스트](../../docs/testing.md)

코드와 문서, 프롬프트에는 MIT 라이선스를 적용합니다. 그림과 샘플 영상에는 별도 조건이 있습니다. 독립적으로 제작한 영상은 사용한 도구와 소재의 조건에 따라 상업적으로 활용할 수 있습니다.

[MIT](../../LICENSE) · [Artwork / 图稿与示范影片](../../ARTWORK.md) · [GitHub Releases](https://github.com/jasonlee16888/animation-styles/releases) · [Issues](https://github.com/jasonlee16888/animation-styles/issues)

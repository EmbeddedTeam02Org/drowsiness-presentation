# 온디바이스 졸음 경보 시스템

**[발표 자료 열람](https://embeddedteam02org.github.io/drowsiness-presentation/)** · [발표 자료 PDF](presentation.pdf) · [편집용 PowerPoint](presentation.pptx) · [발표 대본](script.md)

임베디드시스템 2조 · 박성민, 정선우, 구근호, 정지유

<details>
<summary>프로젝트 및 발표 안내</summary>

Raspberry Pi 5에서 눈 감김률을 계산해 단계별 경보를 울리고, 리모컨으로 곱셈 문제를 풀거나 화면의 단어를 말하면 감시를 재개한다. 발표는 총 14장이며, 12장에서 팀이 촬영한 59초 시연 영상을 연다. [전체 미리보기](preview.jpg) · [실물 시연 영상](https://www.youtube.com/watch?v=nWCbP4ixFPU)

키보드 방향키로 장을 넘기고, `F`로 전체 화면, `N`으로 현재 장의 대본을 연다. 터치 화면에서는 좌우로 넘길 수 있다. [HTML 파일](index.html)을 내려받으면 글꼴과 사진이 포함된 발표를 오프라인으로 열 수 있다. YouTube 시연 영상은 인터넷 연결이 필요하다.

### 원자료

- 실물 사진, 팀원별 역할과 영상 링크는 2조의 기존 발표 자료를 따랐다. LCD 화면과 측정 결과는 [구현 저장소](https://github.com/EmbeddedTeam02Org/embedded_system/tree/a996f9e406b126b61ef446aae6cbfdcadeb0a27c) 및 [Pi 시험 기록](https://github.com/EmbeddedTeam02Org/embedded_system/blob/a996f9e406b126b61ef446aae6cbfdcadeb0a27c/results/REPORT.md)에서 확인할 수 있다.
- 마지막 장은 구현 저장소의 GitHub 첫 화면과 Languages 영역을 캡처한 것이다. HTML에는 [Wanted Sans](https://github.com/wanteddev/wanted-sans)를 [SIL OFL](assets/OFL.txt)에 따라 포함했다. 편집용 PowerPoint에는 Noto Sans KR을 지정했다.

### 다시 만들기

Python 3.12와 Chrome이 설치된 환경에서 저장소 루트를 기준으로 실행한다.

```sh
python -m pip install -r requirements.txt
python build.py
```

`slides.py`에서 문구·노트·좌표를 수정하면 HTML, PPTX, PDF, 대본과 미리보기가 함께 갱신된다.

</details>

# 3DST Laboratory website

서울대학교 3차원 스텔라레이터 및 토카막 연구실의 영문 사이트입니다.
홈, 연구, 구성원, 교수 소개, 논문, 소식, 연락처를 각각 독립된 페이지로 제공합니다.

## 미리보기

Python 3이 있는 환경에서 저장소 루트에서 실행합니다.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

브라우저에서 [로컬 미리보기](http://127.0.0.1:8000)를 엽니다.
빌드된 첫 화면인 `docs/index.html`은 서버 없이도 열 수 있습니다.
하위 페이지의 디렉터리 링크까지 확인하려면 로컬 서버를 사용하세요.

## 콘텐츠 수정

- `content.py`에서 연구 분야, 교수·구성원·졸업생, 논문, 소식 데이터를 수정합니다.
- `build.py`는 메인 화면과 공통 레이아웃을, `sections.py`는 하위 페이지를 생성합니다.
- `docs/assets/site.css`와 `docs/assets/site.js`는 화면 스타일과 메뉴·논문 검색 동작을 정의합니다.
- 내용을 수정한 뒤 `python3 build.py`를 실행하고 변경된 `docs/` 파일도 함께 커밋합니다.

## 사진·영상 교체

- 첫 화면은 `docs/assets/lab-hero.mp4`를 재생합니다. `lab-hero-poster.webp`는 재생 전 표시되는 이미지입니다. 두 파일은 16:9 비율을 사용합니다.
- 구성원 사진은 `docs/assets/portraits/`에 넣고 `content.py`의 해당 사람에게 `"photo": "사진파일.webp"`를 추가합니다. 사진이 없으면 공용 실루엣을 사용합니다. 카드에 맞추려면 얼굴이 중앙에 있는 세로 사진을 사용하세요.
- 연구 카드 이미지는 같은 폴더의 `stellarator.webp`, `3d-physics.webp`, `reactor-design.webp`, `tokamak.webp`입니다. 기존 비율은 920 × 520입니다.
- 연구 카드 그림을 실제 연구 자료로 교체할 경우 `sections.py`의 그림 안내 문구도 해당 자료에 맞춰 바꾸세요.

## GitHub Pages 게시

1. 저장소의 기본 브랜치에 이 폴더의 파일을 올립니다.
2. 저장소에서 **Settings → Pages**를 엽니다.
3. **Build and deployment**의 소스로 **Deploy from a branch**를 선택합니다.
4. 기본 브랜치와 **/docs** 폴더를 선택하고 저장합니다.
5. 같은 화면에서 배포 결과와 사이트 주소를 확인합니다.

[GitHub Pages 공식 가이드](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

연구 및 구성원 정보의 출처는 [현재 서울대 3DST 홈페이지](https://3dst.snu.ac.kr/)입니다.

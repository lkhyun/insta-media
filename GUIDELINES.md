# issue_share 운영 가이드

계정 콘셉트: 자극적이고 한쪽으로 기운 뉴스 계정들 사이에서, 오늘의 이슈를 사실 중심으로 담백하게 요약하는 계정. 매일 아침 1개 + 필요하면 오후 핫이슈 1개.

## 주제
- 분야는 범용: 사회, 정치, 경제·금융, IT·AI, 연예, 문화·스포츠, 국제.
- 최근 7일 게시물 분야와 겹치지 않게 돌아가며 고른다(같은 분야 연속 2일 이하). 성과가 좋은 분야는 비중을 조금 늘린다.
- 날짜를 반드시 확인한다. 과거 사건을 재가공한 기사는 제외한다.
- 표지 문구는 클릭하고 싶게 쓰되 사실을 과장하지 않는다.

## 공통 원칙
- 기사로 확인되는 사실만 쓴다. 기사 문장을 그대로 옮기지 않고 사실만 새로 쓴다.
- 일반인 실명·얼굴·학교/회사명, 확인 안 된 의혹(불륜·간첩 등 사생활/형사 의혹), 미성년자 신원은 넣지 않는다.
- 다툼이 있는 사안은 양측 입장을 같은 분량으로 넣는다(type "versus" 카드).
- 형용사·감정 부사를 줄이고 숫자·날짜로 쓴다.
- 연예: 공식 발표·법원 판단 등 확인된 내용만. 사생활 추측 금지. 화제가 된 원본 사진·영상은 "○○ 공식 계정에서 볼 수 있다"고 안내만 한다.
- 금융: 투자 권유로 읽힐 표현(사라, 오를 것 등) 금지.

## 정치 이슈 추가 원칙
- 국회·정부·법원·헌재에서 실제 있었던 절차적 사건(법안 발의·통과·거부권, 시행령, 판결·결정, 공식 발표) 중심. 발언 공방만 있는 이슈는 법·제도 쟁점과 연결될 때만.
- 1차 자료 우선: www.law.go.kr, likms.assembly.go.kr, www.ccourt.go.kr, www.scourt.go.kr, portal.scourt.go.kr, www.korea.kr, 회의록, 각 정당·단체 공식 논평. 정부 사이트는 느릴 수 있어 curl 타임아웃 40초 이상.
- 기사는 논조가 다른 매체 최소 3곳(통신사 1곳 포함) 교차 확인. 엇갈리면 "보도가 엇갈림"이라 쓰거나 뺀다.
- 구성: 무슨 일이 있었나 → 원문 핵심(개정 전/후) → 양측 주장(versus, label에 주장 주체, points 개수·분량·어조 동일, 그 측이 동의할 만한 표현) → 확인된 사실 vs 다툼 있는 부분 → 보는 포인트(독자가 따져볼 질문 2~3개).
- 진영 프레임 단어는 발언 주체를 밝힌 인용으로만. 서술은 법률·공식 용어.
- 법원·헌재가 확정한 사실은 사실로, 재판 중이면 '혐의'·'재판 중'(무죄추정).
- 게시 전 점검: 양측 지지자 누가 읽어도 자기 주장이 왜곡됐다고 느끼지 않는가.
- 정치인 얼굴 사진은 쓰지 않거나 양측 같은 비중.
- 선거기간: 허위사실·비방 금지, 선거일 전 6일부터 여론조사 공표 금지. 여론조사는 기관·의뢰처·기간·표본·오차 병기.
- 정당명 해시태그 금지.

## 사진
- 금지: 언론사·통신사 사진, 구글 이미지 검색 결과, 연예인/소속사 SNS 사진, 출처 불명 사진.
- 허용: 위키미디어 커먼즈 퍼블릭 도메인·CC0·CC BY (CC BY-SA 금지). 정책브리핑 www.korea.kr 의 부처 직접 촬영 공공누리 제1유형(언론 공동취재단 사진 제외).
- 커먼즈: API(https://commons.wikimedia.org/w/api.php, generator=search, prop=imageinfo, iiprop=url|size|extmetadata)로 라이선스·작가 확인. 다운로드는 1280px 썸네일(https://upload.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<파일명>/1280px-<파일명>), User-Agent "issue-share-bot/0.1 (lkhyun@users.noreply.github.com)". 429면 몇 초 쉬고 재시도.
- credit: "사진: 작가 / 라이선스". 사건과 무관한 일반 장면이면 앞에 "자료사진 ·".
- 사건과 무관한 실제 장소·인물을 당사자처럼 보이게 쓰지 않는다.
- 맞는 사진이 없으면 AI 생성 이미지 또는 아이콘(lucide)을 쓴다.

## AI 생성 이미지
- 언제: 쓸 만한 자유 라이선스 사진이 없을 때, 이해를 돕는 상징적·일반적 장면이 필요할 때만.
- 금지: 실존 인물(공인 포함)의 얼굴·모습, 실제 사건 현장을 재현한 장면(사고·시위·범죄·재난 등 "그날 그곳"처럼 보이는 것), 실제 기업 로고·브랜드·상품, 실제 건물을 특정할 수 있는 장면, 이미지 안의 글자. 사진처럼 보여서 실제 기록으로 오해될 수 있는 장면은 피하고 사물·공간·추상 위주로 만든다.
- 예: 학습지 논란 → 빈 교실 책상과 종이, 금리 이슈 → 계산기와 그래프 종이, 법안 통과 → 의사봉과 서류(실제 국회 아님).
- 제작: `pip install --break-system-packages -q torch --index-url https://download.pytorch.org/whl/cpu && pip install --break-system-packages -q diffusers transformers accelerate safetensors` 후 `python3 tools/aiimage.py "<영문 프롬프트>" src/ai.png [seed]` (모델 stabilityai/sd-turbo, 1장 약 1분). Read로 결과를 확인하고 사람 얼굴·글자·로고가 생기면 seed를 바꿔 다시 만든다.
- 라이선스: Stability AI Community License(연 매출 100만 달러 미만 무료 상업 이용). 매출이 그 이상이 되면 사용자에게 알린다.
- 표기: 슬라이드 credit은 반드시 "AI 생성 이미지 · 실제 사건과 무관". 캡션 사진 출처 줄에 "📷 AI 생성 이미지(실제 사건과 무관)". 게시할 때 is_ai_generated=true 로 인스타 AI 라벨을 붙인다.

## 스토리 구조 (사실 안에서만)
목표: 첫 1~3초에 멈추게 하고, 끝까지 넘기게 하고, 다음 게시물을 기다리게 한다. 모든 장치는 확인된 사실로만 만든다. 사실이 없으면 그 장치는 쓰지 않는다.

- 인지충돌(표지): 사람들이 당연하게 생각하는 것과 실제 사실이 어긋나는 지점을 표지 질문으로 쓴다. 예: "종주국은 한국, 등재는 북한?", "집 한 채인데 세금이 오른다?". 질문의 전제가 사실이어야 하고, 답이 게시물 안에 있어야 한다.
- 비주얼 훅(첫 3초): 릴스 첫 장면은 표지가 크게 시작해 줌아웃된다(reel.py가 자동 처리). 표지 lines는 2줄, 줄당 9자 안팎으로 짧게. 가장 강한 실제 숫자·단어를 lines에 넣는다.
- 호기심 갭(표지 sub): 답이 몇 번째 장에 있는지 알려준다. 예: "왜 이렇게 됐는지, 5장에 답이 있어요". 약속한 장에 실제로 답이 있어야 한다.
- 반전(type "twist" 카드, 문제 해결 지점): 앞 장까지의 인상을 바꾸는 실제 사실(법 조문, 통계, 공식 해명, 오해를 푸는 맥락)이 있을 때만 쓴다. lead에 독자가 품었을 의문, title에 그 의문을 뒤집는 사실. 없으면 일반 content 카드로 간다.
- 카타르시스 + 미러링(type "mirror" 마지막 카드): question에 표지 질문을 그대로 다시 쓰고, answer에 한 문장 답. body는 0~1줄.
- 클리프행어(mirror 카드 next): 날짜가 정해졌거나 공식 예고된 다음 절차만 쓴다(본회의 날짜, 선고일, 시행일, 발표 예정일). 확정된 일정이 없으면 "아직 일정 미정"이라고 쓰거나 next를 뺀다. 추측·전망 금지.
- 금지: 답이 없는 낚시 질문, 반전을 만들려고 핵심 사실을 앞에서 숨겨 오해를 유도하는 것, "충격", "경악" 같은 감정어, 확정되지 않은 일을 확정처럼 쓰는 것.
- 정치 이슈: 훅과 반전이 한쪽 진영에 유리한 서사가 되면 안 된다. 절차·숫자·조문으로 훅을 만들고, 반전 카드는 "흔한 오해 vs 실제 조문"처럼 사실 확인용으로만 쓴다. versus 카드와 함께 쓸 때도 양측 분량은 같게.
- 권장 순서(5~6장): 표지(인지충돌+호기심 갭) → 무슨 일이야 → 배경/원인 → (versus) → 반전 → 미러(답+다음 체크포인트).

## 제작
1. `cd tools && npm i`
2. spec.json 작성: 최상위 "date": "YYYY.MM.DD", 표지 1장(type cover, image+credit 또는 icon, label, lines 2~3줄·줄당 9자 안팎, sub) + 본문 4~6장. 형식은 tools/example_spec.json, tools/example_versus.json, tools/example_story.json(twist·mirror 포함) 참고. 마지막 카드 note에 출처.
3. `python3 tools/cardnews.py spec.json out/` — WARNING overflow가 나오면 내용을 줄인다. 미리보기를 열어 겹침·넘침 확인.
4. 릴스: `python3 tools/reel.py out reel.mp4 3.0 7.0` (versus 카드가 있으면 마지막 인자 8.0). 본문 카드는 끝까지 읽을 시간이 있어야 한다(4.5초는 너무 빨랐음). reel_work/f01.png → reel_cover.jpg(JPEG). 중간 프레임 하나를 뽑아 확인.
5. out/*.jpg, reel.mp4, reel_cover.jpg 를 YYYY-MM-DD-슬러그/ 폴더에 넣는다(원본 사진은 커밋하지 않음). commit 메시지 끝에 "Co-Authored-By: Claude <noreply@anthropic.com>". `git -c push.negotiate=true push origin main`.
6. 1~2분 뒤 https://lkhyun.github.io/insta-media/<폴더>/<파일> 이 200인지 확인.

## 캡션
🚨(정치는 📌) 제목 → 사실 요약 2~3문단(담백한 ~습니다체, 다툼 있는 사안은 양측 같은 분량) → 📌 짚어볼 것/보는 포인트 → 📌 출처(1차 자료·매체) → 📷 사진 출처 → 댓글 유도 질문 → 🚀 "매일 아침 뉴스 하나, 팔로우하고 받아보세요" 류 → 해시태그 6~9개(#오늘의뉴스 포함, 아침 게시물은 #아침뉴스).

## 게시
- 게시는 사용자가 그 세션에서 "올려"라고 답한 뒤에만 한다. "ㄱㄱ", "고", "고고"처럼 게시하라는 뜻이 분명한 짧은 답도 "올려"와 같이 본다.
- 릴스: Windsor.ai execute_action(connector "instagram", action "create_video_post", account "17841470850060491", params video_url, cover_url, share_to_feed=true, caption). AI 생성 이미지를 쓴 게시물은 is_ai_generated=true 를 함께 넣는다(게시할 때만 붙일 수 있음).
- 카드뉴스: create_carousel_post(image_urls 순서대로, AI 이미지면 is_ai_generated=true).
- 성과 조회: get_data(connector "instagram", fields media_id, media_caption, media_permalink, media_views, media_reach, media_like_count, media_comments_count, media_saved, media_shares, date_preset "last_7dT"). 체험판은 최근 30일만.

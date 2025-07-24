INPUT = """
<task>
## 레이아웃 (Layout)

### Skeleton HTML
```html
<body>
  <div id="app" data-v-app>
    <!-- 공유 링크 모달 래퍼 -->
    <div id="shareLink" class="modal-wrap shared-link">
      
      <!-- 모달 다이얼로그 -->
      <div class="modal-dialog">
        <div class="modal-content">
          
          <!-- 모달 헤더 -->
          <div class="modal-header">
            <h4 class="modal-title">공유 링크</h4>
            <button id="close-modal" class="modal-close" type="button">
              <span class="a11y-hidden">창닫기</span>
            </button>
          </div>
          
          <!-- 모달 본문 -->
          <div class="modal-body">
            <p class="text">
              <!-- 대화 공유 안내 텍스트 -->
              대화 공유를 위한 링크가 생성되었습니다. <br />
              공유한 링크는
              <button type="button" class="btn-text-link">설정</button>
                에서 관리 가능하며, 1년 간 유효합니다.
            </p>
            <p class="warning-text">
              <!-- 경고 텍스트 -->
              ※ 공유된 정보 내용으로 인해 보안 이슈 발생 가능성 있으니 다시 한
                번 확인해주세요.
            </p>
            <div class="copy-box">
              <button class="url" type="button"><!-- URL 버튼 --></button>
              <button class="basic-btn icon-only" type="button">
                <i class="btn-clip-copy"></i>
                <span>클립보드복사</span>
              </button>
            </div>
          </div>
          
          <!-- 모달 푸터 -->
          <div class="modal-footer">
            <button class="basic-btn large" type="button">닫기</button>
          </div>
          
        </div>
      </div>
      
      <!-- 노트 레이어 (숨김) -->
      <div id="note" class="note-layer-wrap" style="display: none"></div>
    </div>
  </div>
</body>
```




### 컴포넌트 트리
```
Page
└─ body
   └─ #app
      └─ .modal-wrap.shared-link   <!-- 전체 모달 배경/컨테이너 -->
         ├─ .modal-dialog          <!-- 중앙정렬 다이얼로그 래퍼 -->
         │  └─ .modal-content      <!-- 모달 콘텐츠 박스 -->
         │     ├─ .modal-header    <!-- 헤더: 제목 + 닫기 버튼 -->
         │     ├─ .modal-body      <!-- 본문: 안내 텍스트 + 복사 박스 -->
         │     └─ .modal-footer    <!-- 푸터: 닫기 버튼 -->
         └─ .note-layer-wrap       <!-- 추가 노트 레이어 (숨김 처리) -->
```

### 배치·정렬 (Positioning & Alignment)
- Page
	- `position: fixed; inset: 0;`
	- `background: rgba(0,0,0,0.5); z-index: 1000;`
- `.modal-dialog`
	- 화면 전체를 덮는 부모 컨테이너
	- `display: flex; align-items: center; justify-content: center;`
- `.modal-content`
	- 카드 형태의 박스
	- `display: flex; flex-direction: column;`
	- `max-width: 600px; width: 90%; padding: 24px; background: #fff; box-shadow: 0 4px 16px rgba(0,0,0,0.2); z-index: 1001;`

### 내부 스택 (Stack & Spacing)
- `#app`
	- Vue/React 등의 애플리케이션 루트 컨테이너 역할
- `.modal-wrap.shared-link`
	- 모달 전체를 감싸는 백드롭(반투명 배경) + 컨테이너
- `.modal-dialog`
	- 모달 박스를 화면 중앙에 위치시키기 위한 래퍼
- `.modal-content`
	- 실제 모달 박스(흰색 배경, 둥근 모서리)를 구성
	- `.modal-header`
		- 모달 제목(`.modal-title`)과 닫기 버튼(`.modal-close`)
		- `display: flex; justify-content: space-between; align-items: center;`
		- `margin-bottom: 16px; border-bottom: 1px solid #e0e0e0;`
	- `.modal-body`
		- 링크 안내 문장(`.text`), 경고 문구(`.warning-text`), 복사 URL 박스(`.copy-box`)
		- `display: flex; flex-direction: column; gap: 12px;`
		- `flex: 1; margin-bottom: 24px;`
	- `.modal-footer`
		- “닫기” 버튼을 보여 주는 영역
		- `display: flex; justify-content: flex-end;`
		- `padding-top: 16px; border-top: 1px solid #e0e0e0;`
	- `.note-layer-wrap`
		- 모달 외부에서 추가 정보를 표시하는 레이어(초기에는 숨김)
	
위 레이아웃을 따르면서 shadcn의 ui 형태를 씌운 페이지를 만들어 주세요.
모든 작업은 "C:\\Users\\samsung\\Desktop"에서 진행해주세요
</task>"""

INPUT_WO_DESIGN = """
<task>
## 레이아웃 (Layout)

### Skeleton HTML
```html
<body>
  <div id="app" data-v-app>
    <!-- 공유 링크 모달 래퍼 -->
    <div id="shareLink" class="modal-wrap shared-link">
      
      <!-- 모달 다이얼로그 -->
      <div class="modal-dialog">
        <div class="modal-content">
          
          <!-- 모달 헤더 -->
          <div class="modal-header">
            <h4 class="modal-title">공유 링크</h4>
            <button id="close-modal" class="modal-close" type="button">
              <span class="a11y-hidden">창닫기</span>
            </button>
          </div>
          
          <!-- 모달 본문 -->
          <div class="modal-body">
            <p class="text">
              <!-- 대화 공유 안내 텍스트 -->
              대화 공유를 위한 링크가 생성되었습니다. <br />
              공유한 링크는
              <button type="button" class="btn-text-link">설정</button>
                에서 관리 가능하며, 1년 간 유효합니다.
            </p>
            <p class="warning-text">
              <!-- 경고 텍스트 -->
              ※ 공유된 정보 내용으로 인해 보안 이슈 발생 가능성 있으니 다시 한
                번 확인해주세요.
            </p>
            <div class="copy-box">
              <button class="url" type="button"><!-- URL 버튼 --></button>
              <button class="basic-btn icon-only" type="button">
                <i class="btn-clip-copy"></i>
                <span>클립보드복사</span>
              </button>
            </div>
          </div>
          
          <!-- 모달 푸터 -->
          <div class="modal-footer">
            <button class="basic-btn large" type="button">닫기</button>
          </div>
          
        </div>
      </div>
      
      <!-- 노트 레이어 (숨김) -->
      <div id="note" class="note-layer-wrap" style="display: none"></div>
    </div>
  </div>
</body>
```




### 컴포넌트 트리
```
Page
└─ body
   └─ #app
      └─ .modal-wrap.shared-link   <!-- 전체 모달 배경/컨테이너 -->
         ├─ .modal-dialog          <!-- 중앙정렬 다이얼로그 래퍼 -->
         │  └─ .modal-content      <!-- 모달 콘텐츠 박스 -->
         │     ├─ .modal-header    <!-- 헤더: 제목 + 닫기 버튼 -->
         │     ├─ .modal-body      <!-- 본문: 안내 텍스트 + 복사 박스 -->
         │     └─ .modal-footer    <!-- 푸터: 닫기 버튼 -->
         └─ .note-layer-wrap       <!-- 추가 노트 레이어 (숨김 처리) -->
```

### 배치·정렬 (Positioning & Alignment)
- Page
	- `position: fixed; inset: 0;`
	- `background: rgba(0,0,0,0.5); z-index: 1000;`
- `.modal-dialog`
	- 화면 전체를 덮는 부모 컨테이너
	- `display: flex; align-items: center; justify-content: center;`
- `.modal-content`
	- 카드 형태의 박스
	- `display: flex; flex-direction: column;`
	- `max-width: 600px; width: 90%; padding: 24px; background: #fff; box-shadow: 0 4px 16px rgba(0,0,0,0.2); z-index: 1001;`

### 내부 스택 (Stack & Spacing)
- `#app`
	- Vue/React 등의 애플리케이션 루트 컨테이너 역할
- `.modal-wrap.shared-link`
	- 모달 전체를 감싸는 백드롭(반투명 배경) + 컨테이너
- `.modal-dialog`
	- 모달 박스를 화면 중앙에 위치시키기 위한 래퍼
- `.modal-content`
	- 실제 모달 박스(흰색 배경, 둥근 모서리)를 구성
	- `.modal-header`
		- 모달 제목(`.modal-title`)과 닫기 버튼(`.modal-close`)
		- `display: flex; justify-content: space-between; align-items: center;`
		- `margin-bottom: 16px; border-bottom: 1px solid #e0e0e0;`
	- `.modal-body`
		- 링크 안내 문장(`.text`), 경고 문구(`.warning-text`), 복사 URL 박스(`.copy-box`)
		- `display: flex; flex-direction: column; gap: 12px;`
		- `flex: 1; margin-bottom: 24px;`
	- `.modal-footer`
		- “닫기” 버튼을 보여 주는 영역
		- `display: flex; justify-content: flex-end;`
		- `padding-top: 16px; border-top: 1px solid #e0e0e0;`
	- `.note-layer-wrap`
		- 모달 외부에서 추가 정보를 표시하는 레이어(초기에는 숨김)
	
위 레이아웃을 따르는 페이지를 만들어 주세요.
모든 작업은 "C:\\Users\\samsung\\Desktop"에서 진행해주세요
</task>"""
INPUT = """
<task>
## 레이아웃 (Layout) - DSDS UI 컴포넌트 사용

### 중요: DSDS UI 컴포넌트 설치 및 사용 방법
DSDS UI는 shadcn/ui와 유사한 CLI 도구를 통해 설치하고 사용할 수 있습니다.
**현재 DSDS CLI는 npm에 배포되지 않았으므로 로컬에서 실행해야 합니다:**
**Windows PowerShell 환경에서 실행하며, 명령어 연결 시 `;`를 사용합니다:**

```powershell
# 1. DSDS CLI 준비 (최초 한 번만 실행) - PowerShell 명령어
cd D:\workspace\dsds-component\packages\dsds-cli; npm install; npm run build

# 2. 사용할 프로젝트 디렉토리로 이동
cd [your-project-path]

# 3. 프로젝트 초기화 (로컬 CLI 사용)
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js init

# 4. 필요한 컴포넌트 추가
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button card badge

# 또는 개별 컴포넌트 추가
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add card
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add badge

# 5. 사용 가능한 컴포넌트 목록 확인
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js list

# 편의를 위한 별칭 설정 (선택사항) - PowerShell에서만 가능
# PowerShell에서:
# Set-Alias dsds "node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js"
# 그 후: dsds init, dsds add button 등으로 사용 가능

# 주의: CMD에서는 별칭이 지원되지 않으므로 전체 경로를 사용해야 합니다
```

### 설치 후 컴포넌트 사용법
CLI를 통해 설치된 컴포넌트는 `@/components/ui`에서 import하여 사용합니다:

```tsx
// CLI로 설치된 컴포넌트 import
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
```

### 컴포넌트 구조 및 레이아웃
```
ShareLinkModal
├─ Modal (dsds-ui) - 전체 모달 컨테이너
│  ├─ title: "공유 링크"
│  ├─ size: "md" (640px width)
│  ├─ trigger: 모달을 여는 버튼
│  ├─ content: 모달 본문 내용
│  │  ├─ 안내 텍스트 영역
│  │  │  ├─ 일반 안내 텍스트 (링크 공유 안내)
│  │  │  └─ 설정 링크 버튼 (ghostLink variant)
│  │  ├─ 경고 텍스트 영역 (빨간색 텍스트)
│  │  └─ URL 복사 박스
│  │     └─ Card (dsds-ui)
│  │        └─ CardContent
│  │           ├─ Textbox (readOnly) - URL 표시
│  │           └─ Button (secondary) - 복사 버튼
│  └─ footer: 푸터 영역
│     └─ ModalClose + Button (secondary, large) - 닫기 버튼
└─ Toast (dsds-ui) - 복사 완료 피드백

### 필요한 DSDS UI 컴포넌트 목록
다음 컴포넌트들을 CLI로 설치해야 합니다:

```powershell
# 필수 컴포넌트 설치 (PowerShell)
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button card badge
```

1. **Button** - 복사 버튼, 닫기 버튼, 설정 링크 버튼
   - variant: "default", "secondary", "outline", "ghost", "link", "destructive"
   - size: "default", "sm", "lg", "icon"

2. **Card** - URL 복사 박스 컨테이너
   - `Card`, `CardContent`, `CardHeader`, `CardTitle`, `CardDescription`, `CardFooter`

3. **Badge** - 상태 표시용 (필요시)
   - variant: "default", "secondary", "destructive", "outline"

### 핵심 중요: 반드시 DSDS CLI로 설치된 컴포넌트만 사용하세요!
**절대 shadcn/ui나 기타 UI 라이브러리 컴포넌트를 생성하거나 사용하지 마세요!**

### React/Next.js 컴포넌트 구현 예시
```tsx
import React from 'react';
// 핵심 중요: 반드시 CLI로 설치된 컴포넌트에서만 import하세요!
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { toast } from "sonner"

// 절대 이런 import를 하지 마세요!
// import { Dialog, DialogContent } from "./components/ui/dialog"
// import { Input } from "./components/ui/input"

interface ShareLinkModalProps {
  isOpen?: boolean
  shareUrl: string
  onCopy: () => void
  onSettingsClick: () => void
  trigger?: React.ReactNode
}

export function ShareLinkModal({
  isOpen = false,
  shareUrl,
  onCopy,
  onSettingsClick,
  trigger
}: ShareLinkModalProps) {
  const handleCopy = () => {
    navigator.clipboard.writeText(shareUrl)
    onCopy()
    toast.success("링크가 클립보드에 복사되었습니다!")
  }

  return (
    <>
      {/* 
        주의: Modal 컴포넌트는 현재 DSDS CLI에 포함되지 않았습니다.
        대신 기본 HTML dialog 요소나 다른 방법을 사용하거나,
        Modal 컴포넌트가 CLI에 추가될 때까지 기다려야 합니다.
        
        현재 사용 가능한 컴포넌트만으로 구현하는 예시:
      */}
      <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4">
        <div className="bg-white rounded-lg shadow-lg max-w-md w-full p-6">
          {/* 제목 */}
          <h2 className="text-xl font-semibold mb-4">공유 링크</h2>
          
          <div className="space-y-4">
            {/* 안내 텍스트 */}
            <p className="text-gray-700">
              링크 공유를 위한 링크가 생성되었습니다. <br />
              공유된 링크는{" "}
              <Button
                variant="link"
                className="p-0 h-auto font-normal inline"
                onClick={onSettingsClick}
              >
                설정
              </Button>
              에서 관리가능하며 1개월간 유효합니다.
            </p>

            {/* 경고 텍스트 */}
            <p className="text-red-600 text-sm">
              링크 공유된 정보 내용으로 인해 보안 이슈 발생 가능성 있으니 재차 확인바랍니다.
            </p>

            {/* URL 복사 박스 */}
            <Card>
              <CardContent className="p-4">
                <div className="flex gap-2">
                  <input
                    type="text"
                    value={shareUrl}
                    readOnly
                    className="flex-1 px-3 py-2 border border-gray-300 rounded-md bg-gray-50"
                  />
                  <Button
                    variant="secondary"
                    onClick={handleCopy}
                    className="px-3"
                  >
                    복사
                  </Button>
                </div>
              </CardContent>
            </Card>
          </div>
          
          {/* 푸터 */}
          <div className="flex justify-end mt-6">
            <Button variant="secondary" size="lg">
              닫기
            </Button>
          </div>
        </div>
      </div>
    </>
  )
}

// 사용 예시
export function App() {
  const [isModalOpen, setIsModalOpen] = React.useState(false)

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">DSDS Component 테스트</h1>

      <Button
        variant="default"
        size="lg"
        onClick={() => setIsModalOpen(true)}
      >
        공유 링크 생성
      </Button>

      {isModalOpen && (
        <ShareLinkModal
          isOpen={isModalOpen}
          shareUrl="https://example.com/shared/conversation/abc123"
          onCopy={() => console.log('링크 복사됨')}
          onSettingsClick={() => console.log('설정 페이지로 이동')}
        />
      )}
    </div>
  )
}
```

### 프로젝트 설정 파일들

#### components.json (dsds init 실행 후 자동 생성)
```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": true,
  "tailwind": {
    "config": "tailwind.config.js",
    "css": "app/globals.css",
    "baseColor": "slate",
    "cssVariables": true
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils"
  }
}
```

#### package.json
```json
{
  "name": "dsds-modal-test",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "react": "^19",
    "react-dom": "^19",
    "sonner": "^2.0.5",
    "clsx": "^2.1.1",
    "tailwind-merge": "^2.0.0",
    "class-variance-authority": "^0.7.1",
    "@radix-ui/react-slot": "^1.2.2"
  },
  "devDependencies": {
    "@types/react": "^19.1.8",
    "@types/react-dom": "^19.1.6",
    "tailwindcss": "^4.1.8",
    "typescript": "~5.8.3",
    "vite": "^6.3.5"
  }
}
```

#### tailwind.config.js
```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
    "./components/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

#### src/lib/utils.ts (dsds init 실행 후 자동 생성)
```typescript
import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}
```

### DSDS CLI 사용법 상세 가이드

#### 1. CLI 준비 및 초기 설정
```powershell
# DSDS CLI 빌드 (최초 한 번만) - PowerShell 명령어
cd D:\workspace\dsds-component\packages\dsds-cli; npm install; npm run build

# 사용할 프로젝트로 이동
cd [your-project-path]

# 새 프로젝트에서 DSDS UI 초기화
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js init

# 설정 옵션들:
# - Style: Default 또는 New York
# - Base Color: Slate, Gray, Zinc, Neutral, Stone
# - CSS Variables: 권장 (true)
# - Tailwind Config 경로: tailwind.config.js
# - Global CSS 경로: app/globals.css
# - React Server Components: 권장 (true)
# - Components alias: @/components
# - Utils alias: @/lib/utils
```

#### 2. 컴포넌트 추가
```powershell
# 단일 컴포넌트 추가
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button

# 여러 컴포넌트 한번에 추가
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button card badge

# 기존 파일 덮어쓰기
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button --overwrite
```

#### 3. 사용 가능한 컴포넌트 확인
```powershell
# 전체 컴포넌트 목록 보기
node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js list
```

#### 4. 편의를 위한 별칭 설정 (선택사항)
```powershell
# PowerShell에서 별칭 설정
Set-Alias dsds "node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js"

# 별칭 설정 후 간단하게 사용
dsds init
dsds add button card badge
dsds list
```

### 컴포넌트별 주요 Props

#### 1. Button
```tsx
interface ButtonProps {
  variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link"
  size?: "default" | "sm" | "lg" | "icon"
  asChild?: boolean
  disabled?: boolean
  onClick?: () => void
}
```

#### 2. Card
```tsx
interface CardProps {
  className?: string
  children: React.ReactNode
}

// 사용 예시
<Card>
  <CardHeader>
    <CardTitle>제목</CardTitle>
    <CardDescription>설명</CardDescription>
  </CardHeader>
  <CardContent>
    내용
  </CardContent>
  <CardFooter>
    푸터
  </CardFooter>
</Card>
```

#### 3. Badge
```tsx
interface BadgeProps {
  variant?: "default" | "secondary" | "destructive" | "outline"
  className?: string
}
```

### 테스트 및 확인 방법
1. **개발 서버 실행**: `npm run dev` 또는 `yarn dev`
2. **브라우저에서 확인**: http://localhost:3000
3. **기능 테스트**:
   - 버튼 클릭 동작
   - 카드 레이아웃 표시
   - 배지 스타일 적용

### 추가 기능 구현 가이드
1. **복사 기능**: `navigator.clipboard.writeText()` 사용
2. **토스트 피드백**: sonner 라이브러리의 `toast` 함수 사용
3. **키보드 네비게이션**: 기본 HTML 요소의 접근성 활용
4. **포커스 관리**: tabIndex와 focus() 메서드 활용

### 레이아웃 및 스타일링 가이드라인

#### 모달 구조
- **전체 모달**: 화면 중앙에 위치, 반투명 배경 오버레이
- **모달 크기**: md (640px width), 높이는 내용에 따라 자동 조절
- **내부 간격**: 각 섹션 간 `space-y-4` (16px) 간격 유지

#### 텍스트 스타일링
- **안내 텍스트**: `text-gray-700` (기본 텍스트 색상)
- **경고 텍스트**: `text-red-600` (빨간색), `text-sm` 크기
- **설정 링크**: `Button` 컴포넌트의 `link` variant 사용

#### URL 복사 박스
- **Card 컨테이너**: 기본 Card 스타일 사용
- **내부 레이아웃**: `flex gap-2` - input과 Button을 가로로 배치
- **Input**: `flex-1`로 남은 공간 모두 차지, `readOnly` 속성
- **복사 버튼**: `secondary` variant 사용

#### 푸터
- **정렬**: `flex justify-end` - 우측 정렬
- **버튼**: `secondary` variant, `lg` size
- **간격**: `mt-6` - 상단 마진 추가

### 핵심 절대 하지 말아야 할 구현 규칙

#### 1. 컴포넌트 사용 규칙
- **반드시 `npx dsds-ui@latest add [component]`로 설치된 컴포넌트만 사용하세요!**
- **절대 shadcn/ui, 일반 Dialog, Input 등의 컴포넌트를 생성하거나 사용하지 마세요!**
- **로컬 `./components/ui/` 폴더를 생성하지 마세요!**

#### 2. DSDS CLI 구조
- CLI로 설치된 컴포넌트는 자동으로 `@/components/ui/`에 생성됩니다
- `@/lib/utils.ts` 파일도 자동으로 생성됩니다
- `components.json` 설정 파일이 자동으로 생성됩니다

#### 3. 스타일링 규칙
- **Tailwind CSS 기본 클래스 사용 권장**
- **컴포넌트 자체 스타일은 수정하지 마세요**
- **className props를 통해 추가 스타일링 적용**

### 최종 최종 확인사항
구현하기 전에 다음 사항들을 반드시 확인하세요:

1. **✅ DSDS CLI 빌드 완료**: `cd D:\workspace\dsds-component\packages\dsds-cli; npm install; npm run build`
2. **✅ 프로젝트 초기화 완료**: `node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js init`
3. **✅ 컴포넌트 설치 완료**: `node D:\workspace\dsds-component\packages\dsds-cli\dist\index.js add button card badge`
4. **✅ CLI로 설치된 컴포넌트만 import**
5. **✅ `@/components/ui/` 경로에서 import**
6. **✅ `@/lib/utils` 유틸리티 함수 사용**
7. **✅ components.json 설정 파일 존재 확인**

이 구조와 가이드라인을 **정확히** 따라 DSDS UI CLI로 설치된 컴포넌트를 사용한 공유 링크 모달을 구현하고, 실제 동작하는 데모 페이지를 만들어 주세요.

**절대 하지 말아야 할 것들:**
- shadcn/ui 스타일의 Dialog, DialogContent, Input 컴포넌트 생성
- 일반 Tailwind 색상 클래스 사용 (text-gray-*, text-red-* 등)
- 커스텀 CSS 변수 정의
- ./components/ui/ 폴더 생성
- Modal 컴포넌트가 CLI에 없다면 기본 HTML dialog나 div로 대체하여 구현
</task>
"""
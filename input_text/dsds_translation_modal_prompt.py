INPUT = """
<task>
## 번역 옵션 모달 (Translation Options Modal) - DSDS UI 컴포넌트 사용

### 중요: DSDS UI 컴포넌트 설치 및 사용 방법
DSDS UI는 shadcn/ui와 유사한 CLI 도구를 통해 설치하고 사용할 수 있습니다:

```bash
# 1. 프로젝트 초기화 (한 번만 실행)
npx dsds-ui@latest init

# 2. 필요한 컴포넌트 추가
npx dsds-ui@latest add button card badge select radio-group

# 또는 개별 컴포넌트 추가
npx dsds-ui@latest add button
npx dsds-ui@latest add card
npx dsds-ui@latest add select
npx dsds-ui@latest add radio-group

# 3. 사용 가능한 컴포넌트 목록 확인
npx dsds-ui@latest list
```

### 설치 후 컴포넌트 사용법
CLI를 통해 설치된 컴포넌트는 `@/components/ui`에서 import하여 사용합니다:

```tsx
// CLI로 설치된 컴포넌트 import
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"
import { Label } from "@/components/ui/label"
```

### 컴포넌트 구조 및 레이아웃
```
TranslationOptionsModal
├─ Modal (dsds-ui) - 전체 모달 컨테이너
│  ├─ title: "번역 옵션"
│  ├─ size: "md" (640px width)
│  ├─ trigger: 모달을 여는 버튼
│  ├─ content: 모달 본문 내용
│  │  ├─ Section 1: 기능 선택
│  │  │  ├─ 제목: "기능 선택"
│  │  │  └─ RadioGroup (dsds-ui)
│  │  │     ├─ RadioGroupItem: "번역" (기본 선택)
│  │  │     └─ RadioGroupItem: "요약"
│  │  ├─ Section 2: LLM 선택
│  │  │  ├─ 제목: "LLM 선택"
│  │  │  └─ Select (dsds-ui)
│  │  │     └─ SelectItem: "Gemma 3" (기본 선택)
│  │  └─ Section 3: 언어 선택
│  │     ├─ 제목: "언어 선택"
│  │     └─ Card (dsds-ui) - 언어 선택 박스
│  │        └─ CardContent
│  │           ├─ 원본 문서 언어 Select
│  │           ├─ 화살표 아이콘 (→)
│  │           └─ 번역 언어 Select
│  └─ footer: 푸터 영역
│     ├─ Button (primary, large) - 확인 버튼
│     └─ Button (secondary, large) - 취소 버튼

### 필요한 DSDS UI 컴포넌트 목록
다음 컴포넌트들을 CLI로 설치해야 합니다:

```bash
# 필수 컴포넌트 설치
npx dsds-ui@latest add button card select radio-group label
```

1. **Button** - 확인 버튼, 취소 버튼, 모달 닫기 버튼
   - variant: "default", "secondary", "outline", "ghost", "link", "destructive"
   - size: "default", "sm", "lg", "icon"

2. **Card** - 언어 선택 박스 컨테이너
   - `Card`, `CardContent`, `CardHeader`, `CardTitle`, `CardDescription`, `CardFooter`

3. **Select** - LLM 선택, 언어 선택 드롭다운
   - `Select`, `SelectContent`, `SelectItem`, `SelectTrigger`, `SelectValue`

4. **RadioGroup** - 기능 선택 (번역/요약)
   - `RadioGroup`, `RadioGroupItem`

5. **Label** - 폼 라벨
   - 라디오 버튼, 셀렉트 박스 라벨용

### 핵심 중요: 반드시 DSDS CLI로 설치된 컴포넌트만 사용하세요!
**절대 shadcn/ui나 기타 UI 라이브러리 컴포넌트를 생성하거나 사용하지 마세요!**

### React/Next.js 컴포넌트 구현 예시
```tsx
import React from 'react';
// 핵심 중요: 반드시 CLI로 설치된 컴포넌트에서만 import하세요!
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"
import { Label } from "@/components/ui/label"
import { X, ArrowRight } from "lucide-react"

// 절대 이런 import를 하지 마세요!
// import { Dialog, DialogContent } from "./components/ui/dialog"
// import { Input } from "./components/ui/input"

interface TranslationOptionsModalProps {
  isOpen?: boolean
  onConfirm: (options: TranslationOptions) => void
  onCancel: () => void
  onClose: () => void
  trigger?: React.ReactNode
}

interface TranslationOptions {
  function: 'translation' | 'summary'
  llm: string
  sourceLanguage: string
  targetLanguage: string
}

export function TranslationOptionsModal({
  isOpen = false,
  onConfirm,
  onCancel,
  onClose,
  trigger
}: TranslationOptionsModalProps) {
  const [selectedFunction, setSelectedFunction] = React.useState<'translation' | 'summary'>('translation')
  const [selectedLLM, setSelectedLLM] = React.useState('gemma3')
  const [sourceLanguage, setSourceLanguage] = React.useState('korean')
  const [targetLanguage, setTargetLanguage] = React.useState('english')

  const handleConfirm = () => {
    onConfirm({
      function: selectedFunction,
      llm: selectedLLM,
      sourceLanguage,
      targetLanguage
    })
  }

  if (!isOpen) return null

  return (
    <>
      {/* 
        주의: Modal 컴포넌트는 현재 DSDS CLI에 포함되지 않았습니다.
        대신 기본 HTML dialog 요소나 다른 방법을 사용하거나,
        Modal 컴포넌트가 CLI에 추가될 때까지 기다려야 합니다.
        
        현재 사용 가능한 컴포넌트만으로 구현하는 예시:
      */}
      <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
        <div className="bg-white rounded-lg shadow-lg max-w-md w-full">
          {/* 모달 헤더 */}
          <div className="flex items-center justify-between p-6 border-b">
            <h1 className="text-xl font-semibold">번역 옵션</h1>
            <Button
              variant="ghost"
              size="icon"
              onClick={onClose}
              className="h-6 w-6"
            >
              <X className="h-4 w-4" />
              <span className="sr-only">창닫기</span>
            </Button>
          </div>
          
          {/* 모달 본문 */}
          <div className="p-6 space-y-6">
            {/* Section 1: 기능 선택 */}
            <section>
              <h2 className="text-lg font-medium mb-3">기능 선택</h2>
              <RadioGroup
                value={selectedFunction}
                onValueChange={(value) => setSelectedFunction(value as 'translation' | 'summary')}
                className="space-y-2"
              >
                <div className="flex items-center space-x-2">
                  <RadioGroupItem value="translation" id="radio-translation" />
                  <Label htmlFor="radio-translation">번역</Label>
                </div>
                <div className="flex items-center space-x-2">
                  <RadioGroupItem value="summary" id="radio-summary" />
                  <Label htmlFor="radio-summary">요약</Label>
                </div>
              </RadioGroup>
            </section>

            {/* Section 2: LLM 선택 */}
            <section>
              <h2 className="text-lg font-medium mb-3">LLM 선택</h2>
              <Select value={selectedLLM} onValueChange={setSelectedLLM}>
                <SelectTrigger>
                  <SelectValue placeholder="LLM을 선택하세요" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="gemma3">Gemma 3</SelectItem>
                  <SelectItem value="gpt4">GPT-4</SelectItem>
                  <SelectItem value="claude">Claude</SelectItem>
                </SelectContent>
              </Select>
            </section>

            {/* Section 3: 언어 선택 */}
            <section>
              <h2 className="text-lg font-medium mb-3">언어 선택</h2>
              <Card>
                <CardContent className="p-4">
                  <div className="flex items-center gap-4">
                    {/* 원본 문서 언어 */}
                    <div className="flex-1">
                      <Label className="text-sm text-gray-600 mb-2 block">
                        원본 문서 언어
                      </Label>
                      <Select value={sourceLanguage} onValueChange={setSourceLanguage}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="korean">한국어</SelectItem>
                          <SelectItem value="english">영어</SelectItem>
                          <SelectItem value="japanese">일본어</SelectItem>
                          <SelectItem value="chinese">중국어</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>

                    {/* 화살표 아이콘 */}
                    <div className="flex items-end pb-2">
                      <ArrowRight className="h-4 w-4 text-gray-400" />
                    </div>

                    {/* 번역 언어 */}
                    <div className="flex-1">
                      <Label className="text-sm text-gray-600 mb-2 block">
                        번역 언어
                      </Label>
                      <Select value={targetLanguage} onValueChange={setTargetLanguage}>
                        <SelectTrigger>
                          <SelectValue />
                        </SelectTrigger>
                        <SelectContent>
                          <SelectItem value="korean">한국어</SelectItem>
                          <SelectItem value="english">영어</SelectItem>
                          <SelectItem value="japanese">일본어</SelectItem>
                          <SelectItem value="chinese">중국어</SelectItem>
                        </SelectContent>
                      </Select>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </section>
          </div>
          
          {/* 모달 푸터 */}
          <div className="flex justify-end gap-2 p-6 border-t">
            <Button
              variant="default"
              size="lg"
              onClick={handleConfirm}
              className="px-6"
            >
              확인
            </Button>
            <Button
              variant="secondary"
              size="lg"
              onClick={onCancel}
              className="px-6"
            >
              취소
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

  const handleConfirm = (options: TranslationOptions) => {
    console.log('선택된 옵션:', options)
    setIsModalOpen(false)
  }

  const handleCancel = () => {
    console.log('취소됨')
    setIsModalOpen(false)
  }

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">DSDS 번역 옵션 모달 테스트</h1>

      <Button
        variant="default"
        size="lg"
        onClick={() => setIsModalOpen(true)}
      >
        번역 옵션 열기
      </Button>

      <TranslationOptionsModal
        isOpen={isModalOpen}
        onConfirm={handleConfirm}
        onCancel={handleCancel}
        onClose={() => setIsModalOpen(false)}
      />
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
  "name": "dsds-translation-modal",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {
    "react": "^19",
    "react-dom": "^19",
    "lucide-react": "^0.263.1",
    "clsx": "^2.1.1",
    "tailwind-merge": "^2.0.0",
    "class-variance-authority": "^0.7.1",
    "@radix-ui/react-slot": "^1.2.2",
    "@radix-ui/react-radio-group": "^1.2.2",
    "@radix-ui/react-select": "^2.1.2",
    "@radix-ui/react-label": "^2.1.2"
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

#### 1. 초기 설정
```bash
# 새 프로젝트에서 DSDS UI 초기화
npx dsds-ui@latest init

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
```bash
# 단일 컴포넌트 추가
npx dsds-ui@latest add button

# 여러 컴포넌트 한번에 추가
npx dsds-ui@latest add button card select radio-group label

# 모든 컴포넌트 추가
npx dsds-ui@latest add --all

# 기존 파일 덮어쓰기
npx dsds-ui@latest add button --overwrite
```

#### 3. 사용 가능한 컴포넌트 확인
```bash
# 전체 컴포넌트 목록 보기
npx dsds-ui@latest list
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

#### 3. Select
```tsx
interface SelectProps {
  value?: string
  onValueChange?: (value: string) => void
  disabled?: boolean
}

// 사용 예시
<Select value={value} onValueChange={setValue}>
  <SelectTrigger>
    <SelectValue placeholder="선택하세요" />
  </SelectTrigger>
  <SelectContent>
    <SelectItem value="option1">옵션 1</SelectItem>
    <SelectItem value="option2">옵션 2</SelectItem>
  </SelectContent>
</Select>
```

#### 4. RadioGroup
```tsx
interface RadioGroupProps {
  value?: string
  onValueChange?: (value: string) => void
  disabled?: boolean
}

// 사용 예시
<RadioGroup value={value} onValueChange={setValue}>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option1" id="r1" />
    <Label htmlFor="r1">옵션 1</Label>
  </div>
  <div className="flex items-center space-x-2">
    <RadioGroupItem value="option2" id="r2" />
    <Label htmlFor="r2">옵션 2</Label>
  </div>
</RadioGroup>
```

#### 5. Label
```tsx
interface LabelProps {
  htmlFor?: string
  className?: string
}
```

### 레이아웃 및 스타일링 가이드라인

#### 모달 구조
- **전체 모달**: 화면 중앙에 위치, 반투명 배경 오버레이
- **모달 크기**: md (640px width), 높이는 내용에 따라 자동 조절
- **내부 간격**: 각 섹션 간 `space-y-6` (24px) 간격 유지

#### 섹션별 스타일링
- **섹션 제목**: `text-lg font-medium mb-3` - 18px 크기, 중간 굵기
- **라디오 그룹**: `space-y-2` - 각 옵션 간 8px 간격
- **셀렉트 박스**: 기본 DSDS Select 스타일 사용
- **언어 선택 박스**: Card 컨테이너 내부에 flex 레이아웃으로 배치

#### 언어 선택 박스 레이아웃
- **Card 컨테이너**: 기본 Card 스타일 사용
- **내부 레이아웃**: `flex items-center gap-4` - 가로 배치, 16px 간격
- **각 언어 선택**: `flex-1`로 동일한 너비 차지
- **화살표 아이콘**: 중앙에 위치, `text-gray-400` 색상

#### 모달 푸터
- **정렬**: `flex justify-end gap-2` - 우측 정렬, 8px 간격
- **확인 버튼**: `default` variant, `lg` size, 파란색 배경
- **취소 버튼**: `secondary` variant, `lg` size, 회색 배경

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

### 테스트 및 확인 방법
1. **개발 서버 실행**: `npm run dev` 또는 `yarn dev`
2. **브라우저에서 확인**: http://localhost:3000
3. **기능 테스트**:
   - 라디오 버튼 선택 동작
   - 셀렉트 박스 드롭다운 동작
   - 언어 선택 변경 동작
   - 확인/취소 버튼 클릭 동작

### 추가 기능 구현 가이드
1. **상태 관리**: React useState 훅 사용
2. **폼 검증**: 선택된 값들의 유효성 검사
3. **키보드 네비게이션**: 기본 HTML 요소의 접근성 활용
4. **포커스 관리**: tabIndex와 focus() 메서드 활용
5. **아이콘**: lucide-react 라이브러리 사용 (X, ArrowRight 등)

### 최종 최종 확인사항
구현하기 전에 다음 사항들을 반드시 확인하세요:

1. **✅ `npx dsds-ui@latest init` 실행 완료**
2. **✅ `npx dsds-ui@latest add button card select radio-group label` 실행 완료**
3. **✅ CLI로 설치된 컴포넌트만 import**
4. **✅ `@/components/ui/` 경로에서 import**
5. **✅ `@/lib/utils` 유틸리티 함수 사용**
6. **✅ components.json 설정 파일 존재 확인**

이 구조와 가이드라인을 **정확히** 따라 DSDS UI CLI로 설치된 컴포넌트를 사용한 번역 옵션 모달을 구현하고, 실제 동작하는 데모 페이지를 만들어 주세요.

**절대 하지 말아야 할 것들:**
- shadcn/ui 스타일의 Dialog, DialogContent, Input 컴포넌트 생성
- 일반 Tailwind 색상 클래스 사용 (text-gray-*, text-red-* 등)
- 커스텀 CSS 변수 정의
- ./components/ui/ 폴더 생성
- Modal 컴포넌트가 CLI에 없다면 기본 HTML dialog나 div로 대체하여 구현
</task>
"""
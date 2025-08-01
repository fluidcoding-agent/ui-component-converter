"""
DSDS UI 프롬프트 자동 생성기

사용법:
1. HTML 구조나 레이아웃 설명을 입력
2. 컴포넌트 이름과 설명 입력
3. 자동으로 DSDS UI 프롬프트 생성

예시:
generate_dsds_prompt(
    component_name="TranslationOptionsModal",
    component_title="번역 옵션 모달",
    html_structure="<div class='modal'>...</div>",
    required_components=["button", "card", "select", "radio-group", "label"]
)
"""

def generate_dsds_prompt(
    component_name: str,
    component_title: str,
    html_structure: str,
    required_components: list,
    component_description: str = "",
    additional_features: list = None
):
    """
    DSDS UI 프롬프트를 자동 생성하는 함수
    
    Args:
        component_name: 컴포넌트 이름 (예: "TranslationOptionsModal")
        component_title: 컴포넌트 제목 (예: "번역 옵션 모달")
        html_structure: HTML 구조 또는 레이아웃 설명
        required_components: 필요한 DSDS 컴포넌트 리스트
        component_description: 컴포넌트 설명 (선택사항)
        additional_features: 추가 기능 리스트 (선택사항)
    """
    
    if additional_features is None:
        additional_features = []
    
    # 컴포넌트 구조 분석 및 생성
    component_structure = analyze_html_structure(html_structure)
    
    # 필요한 컴포넌트들의 import 문 생성
    import_statements = generate_import_statements(required_components)
    
    # 컴포넌트별 Props 설명 생성
    component_props = generate_component_props(required_components)
    
    # React 컴포넌트 코드 생성
    react_component = generate_react_component(component_name, component_structure, required_components)
    
    # 최종 프롬프트 생성
    prompt = f'''INPUT = """
<task>
## {component_title} - DSDS UI 컴포넌트 사용

### 중요: DSDS UI 컴포넌트 설치 및 사용 방법
DSDS UI는 shadcn/ui와 유사한 CLI 도구를 통해 설치하고 사용할 수 있습니다:

**현재 DSDS CLI는 npm에 배포되지 않았으므로 로컬에서 실행해야 합니다:**

**Windows PowerShell 환경에서 실행하며, 명령어 연결 시 `;`를 사용합니다:**

```powershell
# 1. DSDS CLI 준비 (최초 한 번만 실행) - PowerShell 명령어
cd D:\\workspace\\dsds-component\\packages\\dsds-cli; npm install; npm run build

# 2. 사용할 프로젝트 디렉토리로 이동
cd [your-project-path]

# 3. 프로젝트 초기화 (로컬 CLI 사용)
node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js init

# 4. 필요한 컴포넌트 추가
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add {" ".join(required_components)}

# 또는 개별 컴포넌트 추가
{generate_individual_install_commands(required_components)}

# 5. 사용 가능한 컴포넌트 목록 확인
node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js list

# 편의를 위한 별칭 설정 (선택사항) - PowerShell에서만 가능
# PowerShell에서:
# Set-Alias dsds "node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js"
# 그 후: dsds init, dsds add button 등으로 사용 가능
# 주의: CMD에서는 별칭이 지원되지 않으므로 전체 경로를 사용해야 합니다
```

### 설치 후 컴포넌트 사용법
CLI를 통해 설치된 컴포넌트는 `@/components/ui`에서 import하여 사용합니다:

```tsx
{import_statements}
```

### 컴포넌트 구조 및 레이아웃
```
{component_structure}
```

### 필요한 DSDS UI 컴포넌트 목록
다음 컴포넌트들을 CLI로 설치해야 합니다:

```powershell
# 필수 컴포넌트 설치 (PowerShell)
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add {" ".join(required_components)}
```

{generate_component_descriptions(required_components)}

### 핵심 중요: 반드시 DSDS CLI로 설치된 컴포넌트만 사용하세요!
**절대 shadcn/ui나 기타 UI 라이브러리 컴포넌트를 생성하거나 사용하지 마세요!**

### React/Next.js 컴포넌트 구현 예시
```tsx
{react_component}
```

### 프로젝트 설정 파일들

#### components.json (dsds init 실행 후 자동 생성)
```json
{{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": true,
  "tailwind": {{
    "config": "tailwind.config.js",
    "css": "app/globals.css",
    "baseColor": "slate",
    "cssVariables": true
  }},
  "aliases": {{
    "components": "@/components",
    "utils": "@/lib/utils"
  }}
}}
```

#### package.json
```json
{{
  "name": "{component_name.lower().replace('modal', '-modal')}",
  "version": "1.0.0",
  "type": "module",
  "dependencies": {{
    "react": "^19",
    "react-dom": "^19",
    "lucide-react": "^0.263.1",
    "clsx": "^2.1.1",
    "tailwind-merge": "^2.0.0",
    "class-variance-authority": "^0.7.1",
    "@radix-ui/react-slot": "^1.2.2"
    {generate_additional_dependencies(required_components)}
  }},
  "devDependencies": {{
    "@types/react": "^19.1.8",
    "@types/react-dom": "^19.1.6",
    "tailwindcss": "^4.1.8",
    "typescript": "~5.8.3",
    "vite": "^6.3.5"
  }}
}}
```

#### tailwind.config.js
```javascript
/** @type {{import('tailwindcss').Config}} */
export default {{
  content: [
    "./index.html",
    "./src/**/*.{{js,ts,jsx,tsx}}",
    "./components/**/*.{{js,ts,jsx,tsx}}"
  ],
  theme: {{
    extend: {{}},
  }},
  plugins: [],
}}
```

#### src/lib/utils.ts (dsds init 실행 후 자동 생성)
```typescript
import {{ type ClassValue, clsx }} from "clsx"
import {{ twMerge }} from "tailwind-merge"

export function cn(...inputs: ClassValue[]) {{
  return twMerge(clsx(inputs))
}}
```

### DSDS CLI 사용법 상세 가이드

#### 1. CLI 준비 및 초기 설정
```powershell
# DSDS CLI 빌드 (최초 한 번만) - PowerShell 명령어
cd D:\\workspace\\dsds-component\\packages\\dsds-cli; npm install; npm run build

# 사용할 프로젝트로 이동
cd [your-project-path]

# 새 프로젝트에서 DSDS UI 초기화
node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js init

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
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add button

# 여러 컴포넌트 한번에 추가
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add {" ".join(required_components)}

# 모든 컴포넌트 추가
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add --all

# 기존 파일 덮어쓰기
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add button --overwrite
```

#### 3. 사용 가능한 컴포넌트 확인
```powershell
# 전체 컴포넌트 목록 보기
npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js list
```

#### 4. 편의를 위한 별칭 설정 (선택사항)
```powershell
# PowerShell에서 별칭 설정
Set-Alias dsds "node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js"

# 별칭 설정 후 간단하게 사용
dsds init
dsds add {" ".join(required_components)}
dsds list
```

### 컴포넌트별 주요 Props

{component_props}

### 레이아웃 및 스타일링 가이드라인

{generate_styling_guidelines(component_structure)}

### 핵심 절대 하지 말아야 할 구현 규칙

#### 1. 컴포넌트 사용 규칙
- **반드시 `npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add [component]`로 설치된 컴포넌트만 사용하세요!**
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
{generate_test_items(required_components)}

### 추가 기능 구현 가이드
1. **상태 관리**: React useState 훅 사용
2. **폼 검증**: 선택된 값들의 유효성 검사
3. **키보드 네비게이션**: 기본 HTML 요소의 접근성 활용
4. **포커스 관리**: tabIndex와 focus() 메서드 활용
5. **아이콘**: lucide-react 라이브러리 사용
{generate_additional_features(additional_features)}

### 최종 최종 확인사항
구현하기 전에 다음 사항들을 반드시 확인하세요:

1. **✅ `node D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js init` 실행 완료**
2. **✅ `npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add {" ".join(required_components)}` 실행 완료**
3. **✅ CLI로 설치된 컴포넌트만 import**
4. **✅ `@/components/ui/` 경로에서 import**
5. **✅ `@/lib/utils` 유틸리티 함수 사용**
6. **✅ components.json 설정 파일 존재 확인**

이 구조와 가이드라인을 **정확히** 따라 DSDS UI CLI로 설치된 컴포넌트를 사용한 {component_title}을 구현하고, 실제 동작하는 데모 페이지를 만들어 주세요.

**절대 하지 말아야 할 것들:**
- shadcn/ui 스타일의 Dialog, DialogContent, Input 컴포넌트 생성
- 일반 Tailwind 색상 클래스 사용 (text-gray-*, text-red-* 등)
- 커스텀 CSS 변수 정의
- ./components/ui/ 폴더 생성
- Modal 컴포넌트가 CLI에 없다면 기본 HTML dialog나 div로 대체하여 구현
</task>
"""'''
    
    return prompt

def analyze_html_structure(html_structure: str) -> str:
    """HTML 구조를 분석하여 컴포넌트 구조 트리를 생성"""
    # 간단한 HTML 파싱 및 구조 분석
    # 실제로는 더 정교한 파싱이 필요하지만, 예시로 기본 구조 제공
    
    structure_lines = [
        "ComponentName",
        "├─ Modal (dsds-ui) - 전체 모달 컨테이너",
        "│  ├─ title: \"컴포넌트 제목\"",
        "│  ├─ size: \"md\" (640px width)",
        "│  ├─ trigger: 모달을 여는 버튼",
        "│  ├─ content: 모달 본문 내용",
        "│  │  └─ [HTML 구조에 따른 내용]",
        "│  └─ footer: 푸터 영역",
        "│     └─ Button 컴포넌트들"
    ]
    
    return "\n".join(structure_lines)

def generate_import_statements(components: list) -> str:
    """필요한 컴포넌트들의 import 문 생성"""
    imports = []
    
    # 기본 React import
    imports.append("import React from 'react';")
    imports.append("// 핵심 중요: 반드시 CLI로 설치된 컴포넌트에서만 import하세요!")
    
    # 각 컴포넌트별 import 생성
    component_imports = {
        "button": 'import { Button } from "@/components/ui/button"',
        "card": 'import { Card, CardContent, CardHeader, CardTitle, CardDescription, CardFooter } from "@/components/ui/card"',
        "select": 'import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"',
        "radio-group": 'import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"',
        "label": 'import { Label } from "@/components/ui/label"',
        "input": 'import { Input } from "@/components/ui/input"',
        "textarea": 'import { Textarea } from "@/components/ui/textarea"',
        "checkbox": 'import { Checkbox } from "@/components/ui/checkbox"',
        "badge": 'import { Badge } from "@/components/ui/badge"',
        "avatar": 'import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"',
        "tabs": 'import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"'
    }
    
    for component in components:
        if component in component_imports:
            imports.append(component_imports[component])
    
    # 아이콘 import
    imports.append('import { X, ArrowRight } from "lucide-react"')
    
    # 금지된 import 예시
    imports.append("")
    imports.append("// 절대 이런 import를 하지 마세요!")
    imports.append('// import { Dialog, DialogContent } from "./components/ui/dialog"')
    imports.append('// import { Input } from "./components/ui/input"')
    
    return "\n".join(imports)

def generate_individual_install_commands(components: list) -> str:
    """개별 컴포넌트 설치 명령어 생성"""
    commands = []
    for component in components:
        commands.append(f"npx D:\\workspace\\dsds-component\\packages\\dsds-cli\\dist\\index.js add {component}")
    return "\n".join(commands)

def generate_component_descriptions(components: list) -> str:
    """컴포넌트별 설명 생성"""
    descriptions = {
        "button": """1. **Button** - 확인 버튼, 취소 버튼, 모달 닫기 버튼
   - variant: "default", "secondary", "outline", "ghost", "link", "destructive"
   - size: "default", "sm", "lg", "icon\"""",
        "card": """2. **Card** - 컨테이너 박스
   - `Card`, `CardContent`, `CardHeader`, `CardTitle`, `CardDescription`, `CardFooter`""",
        "select": """3. **Select** - 드롭다운 선택
   - `Select`, `SelectContent`, `SelectItem`, `SelectTrigger`, `SelectValue`""",
        "radio-group": """4. **RadioGroup** - 라디오 버튼 그룹
   - `RadioGroup`, `RadioGroupItem`""",
        "label": """5. **Label** - 폼 라벨
   - 라디오 버튼, 셀렉트 박스 라벨용""",
        "input": """6. **Input** - 텍스트 입력 필드
   - type, placeholder, value, onChange 등""",
        "textarea": """7. **Textarea** - 여러 줄 텍스트 입력
   - rows, cols, placeholder, value, onChange 등""",
        "checkbox": """8. **Checkbox** - 체크박스
   - checked, onCheckedChange 등""",
        "badge": """9. **Badge** - 상태 표시용
   - variant: "default", "secondary", "destructive", "outline\"""",
        "avatar": """10. **Avatar** - 프로필 이미지
   - `Avatar`, `AvatarFallback`, `AvatarImage`""",
        "tabs": """11. **Tabs** - 탭 네비게이션
   - `Tabs`, `TabsContent`, `TabsList`, `TabsTrigger`"""
    }
    
    result = []
    for i, component in enumerate(components, 1):
        if component in descriptions:
            # 번호를 올바르게 조정
            desc = descriptions[component].replace(f"{list(descriptions.keys()).index(component) + 1}.", f"{i}.")
            result.append(desc)
    
    return "\n\n".join(result)

def generate_additional_dependencies(components: list) -> str:
    """추가 의존성 생성"""
    deps = []
    
    if "radio-group" in components:
        deps.append('    "@radix-ui/react-radio-group": "^1.2.2"')
    if "select" in components:
        deps.append('    "@radix-ui/react-select": "^2.1.2"')
    if "label" in components:
        deps.append('    "@radix-ui/react-label": "^2.1.2"')
    if "checkbox" in components:
        deps.append('    "@radix-ui/react-checkbox": "^1.1.2"')
    if "tabs" in components:
        deps.append('    "@radix-ui/react-tabs": "^1.1.2"')
    if "avatar" in components:
        deps.append('    "@radix-ui/react-avatar": "^1.1.2"')
    
    if deps:
        return ",\n" + ",\n".join(deps)
    return ""

def generate_component_props(components: list) -> str:
    """컴포넌트별 Props 설명 생성"""
    props_descriptions = {
        "button": """#### 1. Button
```tsx
interface ButtonProps {
  variant?: "default" | "destructive" | "outline" | "secondary" | "ghost" | "link"
  size?: "default" | "sm" | "lg" | "icon"
  asChild?: boolean
  disabled?: boolean
  onClick?: () => void
}
```""",
        "card": """#### 2. Card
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
```""",
        "select": """#### 3. Select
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
```""",
        "radio-group": """#### 4. RadioGroup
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
```""",
        "label": """#### 5. Label
```tsx
interface LabelProps {
  htmlFor?: string
  className?: string
}
```""",
        "input": """#### 6. Input
```tsx
interface InputProps {
  type?: string
  placeholder?: string
  value?: string
  onChange?: (e: React.ChangeEvent<HTMLInputElement>) => void
  disabled?: boolean
  readOnly?: boolean
}
```""",
        "textarea": """#### 7. Textarea
```tsx
interface TextareaProps {
  placeholder?: string
  value?: string
  onChange?: (e: React.ChangeEvent<HTMLTextAreaElement>) => void
  rows?: number
  disabled?: boolean
  readOnly?: boolean
}
```""",
        "checkbox": """#### 8. Checkbox
```tsx
interface CheckboxProps {
  checked?: boolean
  onCheckedChange?: (checked: boolean) => void
  disabled?: boolean
}
```""",
        "badge": """#### 9. Badge
```tsx
interface BadgeProps {
  variant?: "default" | "secondary" | "destructive" | "outline"
  className?: string
}
```""",
        "avatar": """#### 10. Avatar
```tsx
interface AvatarProps {
  className?: string
}

// 사용 예시
<Avatar>
  <AvatarImage src="/avatar.jpg" alt="Profile" />
  <AvatarFallback>CN</AvatarFallback>
</Avatar>
```""",
        "tabs": """#### 11. Tabs
```tsx
interface TabsProps {
  value?: string
  onValueChange?: (value: string) => void
  orientation?: "horizontal" | "vertical"
}

// 사용 예시
<Tabs value={activeTab} onValueChange={setActiveTab}>
  <TabsList>
    <TabsTrigger value="tab1">탭 1</TabsTrigger>
    <TabsTrigger value="tab2">탭 2</TabsTrigger>
  </TabsList>
  <TabsContent value="tab1">탭 1 내용</TabsContent>
  <TabsContent value="tab2">탭 2 내용</TabsContent>
</Tabs>
```"""
    }
    
    result = []
    for i, component in enumerate(components, 1):
        if component in props_descriptions:
            # 번호를 올바르게 조정
            desc = props_descriptions[component].replace(f"#### {list(props_descriptions.keys()).index(component) + 1}.", f"#### {i}.")
            result.append(desc)
    
    return "\n\n".join(result)

def generate_react_component(component_name: str, structure: str, components: list) -> str:
    """React 컴포넌트 코드 생성"""
    # 기본 컴포넌트 템플릿
    template = f"""import React from 'react';
// 핵심 중요: 반드시 CLI로 설치된 컴포넌트에서만 import하세요!
{generate_import_statements(components).split('// 핵심 중요:')[1].split('// 절대 이런')[0].strip()}
import {{ X }} from "lucide-react"

interface {component_name}Props {{
  isOpen?: boolean
  onConfirm?: () => void
  onCancel?: () => void
  onClose?: () => void
  trigger?: React.ReactNode
}}

export function {component_name}({{
  isOpen = false,
  onConfirm,
  onCancel,
  onClose,
  trigger
}}: {component_name}Props) {{
  if (!isOpen) return null

  return (
    <>
      {{/* 
        주의: Modal 컴포넌트는 현재 DSDS CLI에 포함되지 않았습니다.
        대신 기본 HTML dialog 요소나 다른 방법을 사용하거나,
        Modal 컴포넌트가 CLI에 추가될 때까지 기다려야 합니다.
        
        현재 사용 가능한 컴포넌트만으로 구현하는 예시:
      */}}
      <div className="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
        <div className="bg-white rounded-lg shadow-lg max-w-md w-full">
          {{/* 모달 헤더 */}}
          <div className="flex items-center justify-between p-6 border-b">
            <h1 className="text-xl font-semibold">컴포넌트 제목</h1>
            <Button
              variant="ghost"
              size="icon"
              onClick={{onClose}}
              className="h-6 w-6"
            >
              <X className="h-4 w-4" />
              <span className="sr-only">창닫기</span>
            </Button>
          </div>
          
          {{/* 모달 본문 */}}
          <div className="p-6 space-y-6">
            {{/* 여기에 실제 컴포넌트 내용 구현 */}}
            <div>컴포넌트 내용을 구현하세요</div>
          </div>
          
          {{/* 모달 푸터 */}}
          <div className="flex justify-end gap-2 p-6 border-t">
            <Button
              variant="default"
              size="lg"
              onClick={{onConfirm}}
              className="px-6"
            >
              확인
            </Button>
            <Button
              variant="secondary"
              size="lg"
              onClick={{onCancel}}
              className="px-6"
            >
              취소
            </Button>
          </div>
        </div>
      </div>
    </>
  )
}}

// 사용 예시
export function App() {{
  const [isModalOpen, setIsModalOpen] = React.useState(false)

  const handleConfirm = () => {{
    console.log('확인됨')
    setIsModalOpen(false)
  }}

  const handleCancel = () => {{
    console.log('취소됨')
    setIsModalOpen(false)
  }}

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">DSDS {component_name} 테스트</h1>

      <Button
        variant="default"
        size="lg"
        onClick={{() => setIsModalOpen(true)}}
      >
        모달 열기
      </Button>

      <{component_name}
        isOpen={{isModalOpen}}
        onConfirm={{handleConfirm}}
        onCancel={{handleCancel}}
        onClose={{() => setIsModalOpen(false)}}
      />
    </div>
  )
}}"""
    
    return template

def generate_styling_guidelines(structure: str) -> str:
    """스타일링 가이드라인 생성"""
    return """#### 모달 구조
- **전체 모달**: 화면 중앙에 위치, 반투명 배경 오버레이
- **모달 크기**: md (640px width), 높이는 내용에 따라 자동 조절
- **내부 간격**: 각 섹션 간 `space-y-6` (24px) 간격 유지

#### 섹션별 스타일링
- **섹션 제목**: `text-lg font-medium mb-3` - 18px 크기, 중간 굵기
- **컨테이너**: 기본 DSDS 컴포넌트 스타일 사용
- **간격**: 일관된 간격 유지

#### 모달 푸터
- **정렬**: `flex justify-end gap-2` - 우측 정렬, 8px 간격
- **확인 버튼**: `default` variant, `lg` size
- **취소 버튼**: `secondary` variant, `lg` size"""

def generate_test_items(components: list) -> str:
    """테스트 항목 생성"""
    test_items = {
        "button": "   - 버튼 클릭 동작",
        "card": "   - 카드 레이아웃 표시",
        "select": "   - 셀렉트 박스 드롭다운 동작",
        "radio-group": "   - 라디오 버튼 선택 동작",
        "input": "   - 텍스트 입력 동작",
        "textarea": "   - 여러 줄 텍스트 입력 동작",
        "checkbox": "   - 체크박스 선택 동작",
        "badge": "   - 배지 스타일 적용",
        "avatar": "   - 아바타 이미지 표시",
        "tabs": "   - 탭 전환 동작"
    }
    
    result = []
    for component in components:
        if component in test_items:
            result.append(test_items[component])
    
    return "\n".join(result)

def generate_additional_features(features: list) -> str:
    """추가 기능 생성"""
    if not features:
        return ""
    
    result = []
    for i, feature in enumerate(features, 6):
        result.append(f"{i}. **{feature}**")
    
    return "\n".join(result)

# 사용 예시
if __name__ == "__main__":
    # 번역 옵션 모달 예시
    translation_prompt = generate_dsds_prompt(
        component_name="TranslationOptionsModal",
        component_title="번역 옵션 모달",
        html_structure="""
        <div class="modal-wrap translation-option">
          <div class="modal-dialog">
            <div class="modal-content">
              <div class="modal-header">
                <h1 class="modal-title">번역 옵션</h1>
                <button class="modal-close" type="button">
                  <span class="a11y-hidden">창닫기</span>
                </button>
              </div>
              <div class="modal-body">
                <section>
                  <h2 class="title-text">기능 선택</h2>
                  <ul>
                    <li class="custom-radio">
                      <input type="radio" id="radio-requestTrans" checked value="on">
                      <label for="radio-requestTrans">번역</label>
                    </li>
                    <li class="custom-radio">
                      <input type="radio" id="radio-requestSumm" value="on">
                      <label for="radio-requestSumm">요약</label>
                    </li>
                  </ul>
                </section>
                <section>
                  <h2 class="title-text">LLM 선택</h2>
                  <select class="ds-select">
                    <option selected value>Gemma 3</option>
                  </select>
                </section>
                <section>
                  <h2 class="title-text">언어 선택</h2>
                  <ul class="option-box">
                    <li>
                      <p class="label">원본 문서 언어</p>
                      <select class="ds-select">
                        <option value="korean" selected>한국어</option>
                        <option value="english">영어</option>
                      </select>
                    </li>
                    <li class="arrow">
                      <img src="arrow.png" alt="">
                    </li>
                    <li>
                      <p class="label">번역 언어</p>
                      <select class="ds-select">
                        <option value="korean" selected>한국어</option>
                        <option value="english">영어</option>
                      </select>
                    </li>
                  </ul>
                </section>
              </div>
              <div class="modal-footer">
                <button class="basic-btn large brand" type="button">확인</button>
                <button class="basic-btn large" type="button">취소</button>
              </div>
            </div>
          </div>
        </div>
        """,
        required_components=["button", "card", "select", "radio-group", "label"],
        component_description="사용자가 번역 또는 요약 기능을 선택하고, LLM과 언어를 설정할 수 있는 모달",
        additional_features=["상태 관리", "폼 검증", "다국어 지원"]
    )
    
    print(translation_prompt)
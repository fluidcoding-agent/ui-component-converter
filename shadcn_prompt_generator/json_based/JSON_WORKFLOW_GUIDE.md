# JSON 기반 shadcn/ui Variant 선택 시스템

## 🎯 접근 방식

당신이 제안한 방식을 완벽하게 구현했습니다:

```text
1단계: HTML 분석 → 컴포넌트 추출 → JSON 생성
2단계: 사용자가 JSON에서 variant 선택 및 편집
3단계: 편집된 JSON 기반으로 shadcn 코드 생성
```

## 🚀 사용법

### 1단계: HTML에서 컴포넌트 추출

```python
from json_component_extractor import JsonComponentExtractor

extractor = JsonComponentExtractor()
json_path = extractor.extract_components_to_json(html_string, "my_components.json")
```

**결과:** 다음과 같은 JSON 파일이 생성됩니다:

```json
{
  "project_info": {
    "name": "Extracted Components",
    "description": "HTML에서 추출된 shadcn/ui 컴포넌트들",
    "total_components": 8
  },
  "components": {
    "Button": {
      "description": "클릭 가능한 버튼 컴포넌트",
      "detected_classes": ["basic-btn", "icon-only"],
      "options": {
        "variants": {
          "available": ["default", "destructive", "outline", "secondary", "ghost", "link"],
          "selected": "default",
          "description": "컴포넌트 스타일 변형"
        },
        "sizes": {
          "available": ["default", "sm", "lg", "icon"],
          "selected": "default",
          "description": "컴포넌트 크기"
        },
        "props": {
          "available": ["disabled", "asChild", "className", "onClick"],
          "selected": {},
          "description": "추가 속성들"
        }
      },
      "usage_example": "<Button variant=\"default\" size=\"default\">{children}</Button>"
    }
  }
}
```

### 2단계: JSON 편집으로 variant 선택

사용자가 원하는 스타일로 `"selected"` 필드를 편집:

```json
{
  "components": {
    "Button": {
      "options": {
        "variants": {
          "selected": "outline"          // ← 변경
        },
        "sizes": {
          "selected": "sm"               // ← 변경
        },
        "props": {
          "selected": {                  // ← 추가
            "className": "hover:bg-blue-50 transition-colors"
          }
        }
      }
    }
  }
}
```

### 3단계: 편집된 JSON으로 코드 생성

```python
from json_component_extractor import JsonBasedShadcnMapper

mapper = JsonBasedShadcnMapper()
result = mapper.convert_with_json_workflow(html_string, "edited_components.json")
```

**결과:**

```jsx
<Button variant="outline" size="sm" className="hover:bg-blue-50 transition-colors">
  클립보드복사
</Button>
```

## 💡 JSON 구조 상세 설명

### 컴포넌트별 설정 구조

```json
{
  "ComponentName": {
    "description": "컴포넌트 설명",
    "detected_classes": ["원본 HTML의 CSS 클래스들"],
    "options": {
      "variants": {
        "available": ["사용 가능한 모든 variant"],
        "selected": "사용자가 선택한 variant",
        "description": "설명"
      },
      "sizes": {
        "available": ["사용 가능한 모든 size"],
        "selected": "사용자가 선택한 size",
        "description": "설명"
      },
      "props": {
        "available": ["사용 가능한 모든 props"],
        "selected": {
          "prop명": "prop값"
        },
        "description": "설명"
      }
    },
    "usage_example": "실제 사용 예시"
  }
}
```

## 🎨 실제 사용 예시

### 예시 1: Button 컴포넌트 커스터마이징

**원본 HTML:**

```html
<button class="basic-btn icon-only">클립보드복사</button>
```

**생성된 JSON:**

```json
{
  "Button": {
    "options": {
      "variants": {
        "available": ["default", "destructive", "outline", "secondary", "ghost", "link"],
        "selected": "default"
      },
      "sizes": {
        "available": ["default", "sm", "lg", "icon"],
        "selected": "default"
      }
    }
  }
}
```

**사용자 편집:**

```json
{
  "Button": {
    "options": {
      "variants": {
        "selected": "outline"     // 변경
      },
      "sizes": {
        "selected": "sm"          // 변경
      },
      "props": {
        "selected": {
          "className": "font-medium hover:bg-gray-50"  // 추가
        }
      }
    }
  }
}
```

**최종 결과:**

```jsx
<Button variant="outline" size="sm" className="font-medium hover:bg-gray-50">
  클립보드복사
</Button>
```

### 예시 2: Dialog 컴포넌트 설정

**편집 전:**

```json
{
  "DialogContent": {
    "options": {
      "sizes": {
        "available": ["sm", "md", "lg", "xl", "2xl", "full"],
        "selected": "sm"
      }
    }
  }
}
```

**편집 후:**

```json
{
  "DialogContent": {
    "options": {
      "sizes": {
        "selected": "lg"          // 변경
      },
      "props": {
        "selected": {
          "className": "sm:max-w-2xl"  // 추가
        }
      }
    }
  }
}
```

**결과:**

```jsx
<DialogContent size="lg" className="sm:max-w-2xl">
  {/* content */}
</DialogContent>
```

## 🔧 고급 기능

### 1. 컴포넌트 활성화/비활성화

```json
{
  "Button": {
    "enabled": false,    // 이 컴포넌트는 기본 div로 처리
    "options": {
      // ...
    }
  }
}
```

### 2. 조건부 props 설정

```json
{
  "Input": {
    "options": {
      "props": {
        "selected": {
          "type": "email",
          "placeholder": "이메일을 입력하세요",
          "required": true,
          "className": "border-blue-300 focus:border-blue-500"
        }
      }
    }
  }
}
```

### 3. 프로젝트 정보 활용

```json
{
  "project_info": {
    "name": "Company Design System",
    "description": "우리 회사 표준 컴포넌트 설정",
    "version": "1.2.0",
    "brand_colors": {
      "primary": "blue",
      "secondary": "gray"
    }
  }
}
```

## ✅ 장점

1. **🎯 직관적**: JSON 구조로 한눈에 파악 가능
2. **🔄 재사용**: 설정 파일을 여러 프로젝트에서 재사용
3. **👥 협업**: 팀원들과 설정 공유 용이
4. **📝 추적**: Git으로 설정 변경사항 관리
5. **🚀 확장성**: 새로운 컴포넌트/variant 쉽게 추가

## 🎯 권장 워크플로우

```text
1. HTML 제공 → 컴포넌트 자동 추출 → JSON 생성
2. JSON 파일 편집 → variant/size/props 선택
3. 편집된 JSON → shadcn 코드 자동 생성
4. Git에 JSON 설정 저장 → 팀 공유
5. 필요시 JSON 재편집 → 즉시 반영
```

이 방식이 당신이 원했던 **"컴포넌트 감지 → 사용자 선택 → 설정 저장 → 코드 생성"** 워크플로우를 완벽하게 구현합니다!

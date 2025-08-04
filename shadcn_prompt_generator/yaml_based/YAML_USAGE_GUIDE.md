# YAML을 사용한 shadcn variant 설정 가이드

## 🎯 YAML 방식의 장점

1. **📝 설정 재사용**: 한 번 설정하면 계속 사용 가능
2. **🔄 팀 공유**: Git으로 설정 파일 공유
3. **📊 버전 관리**: 설정 변경사항 추적
4. **🎨 일관성**: 프로젝트 전체에 동일한 디자인 적용

## 🚀 사용 방법

### 1단계: 기본 사용법

```python
from yaml_based_mapper import YamlBasedShadcnMapper

mapper = YamlBasedShadcnMapper()

# 기존 설정 사용
result = mapper.convert_with_yaml_config(html_string, "minimal")

# 새 설정 생성
result = mapper.convert_with_yaml_config(html_string)  # config_name=None
```

### 2단계: YAML 설정 파일 구조

```yaml
project:
  name: "My Shadcn Project"
  description: "shadcn/ui 컴포넌트 설정"
  version: "1.0.0"

theme:
  overall_style: "modern"        # minimal, modern, vibrant
  preferred_size: "default"      # sm, default, lg
  use_icons: true
  brand_color: "default"

components:
  Button:
    enabled: true
    variant: "outline"           # default, destructive, outline, secondary, ghost, link
    size: "default"              # default, sm, lg, icon
    props:
      className: "font-medium"   # 추가 CSS 클래스
      disabled: false            # boolean 속성

  Dialog:
    enabled: true
    props:
      modal: true
      className: ""

  Input:
    enabled: true
    size: "default"              # default, sm, lg
    props:
      placeholder: "입력하세요"
      className: "border-2"
```

### 3단계: 사전 정의된 템플릿

#### 🎨 Minimal 스타일

```yaml
# shadcn_configs/minimal.yaml
theme:
  overall_style: "minimal"
  preferred_size: "sm"

components:
  Button:
    variant: "outline"
    size: "sm"
  Badge:
    variant: "outline"
```

#### 🏢 Corporate 스타일

```yaml
# shadcn_configs/corporate.yaml
theme:
  overall_style: "modern"
  preferred_size: "default"

components:
  Button:
    variant: "default"
    size: "default"
  Badge:
    variant: "secondary"
```

#### 🌈 Vibrant 스타일

```yaml
# shadcn_configs/vibrant.yaml
theme:
  overall_style: "vibrant"
  preferred_size: "lg"

components:
  Button:
    variant: "default"
    size: "lg"
    props:
      className: "font-semibold"
```

## 💡 실제 사용 시나리오

### 시나리오 1: 새 프로젝트 시작

```bash
# 1. 기본 템플릿 생성
python yaml_based_mapper.py

# 2. 생성된 YAML 파일 편집
# 3. 다시 실행하여 결과 확인
```

### 시나리오 2: 팀 프로젝트 설정 공유

```bash
# 1. 팀 리드가 설정 파일 생성
cp company_style.yaml shadcn_configs/

# 2. 팀원들이 동일한 설정 사용
python yaml_based_mapper.py
# 선택: 1 (기존 설정 사용)
# 입력: company_style
```

### 시나리오 3: A/B 테스트용 설정

```yaml
# shadcn_configs/version_a.yaml
components:
  Button:
    variant: "outline"
    size: "sm"

# shadcn_configs/version_b.yaml
components:
  Button:
    variant: "default"
    size: "lg"
```

## 🔧 고급 설정

### 조건부 설정

```yaml
components:
  Button:
    variant: "outline"
    # 특정 상황에서만 적용되는 props
    props:
      className: "hover:bg-blue-50"
      disabled: false
```

### 컴포넌트별 세부 설정

```yaml
components:
  DialogContent:
    size: "lg"                   # sm, md, lg, xl, 2xl, full
    props:
      className: "sm:max-w-2xl"  # 반응형 크기

  Input:
    size: "default"
    props:
      type: "text"               # input type
      placeholder: "여기에 입력"
      readOnly: false
```

## 📋 설정 검증

YAML 설정 파일 작성 후 검증하는 방법:

```python
from yaml_variant_manager import YamlVariantManager

manager = YamlVariantManager()
errors = manager.validate_config("my_config.yaml")

if errors:
    print("❌ 오류:", errors)
else:
    print("✅ 설정 파일이 올바릅니다!")
```

## 🎯 권장 워크플로우

```
1. 프로젝트 시작 시 기본 템플릿 생성
   ↓
2. 디자인 시스템에 맞게 YAML 편집
   ↓
3. Git에 설정 파일 커밋
   ↓
4. 팀원들과 설정 공유
   ↓
5. 필요시 버전별로 설정 파일 관리
```

이 방식으로 shadcn variant의 복잡성을 효과적으로 관리할 수 있습니다!
